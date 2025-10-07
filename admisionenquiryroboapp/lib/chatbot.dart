import 'package:flutter/material.dart';
import 'package:dio/dio.dart';
import 'package:lottie/lottie.dart';
import '../apiservice.dart';

class ChatScreen extends StatefulWidget {
  const ChatScreen({super.key});

  @override
  State<ChatScreen> createState() => _ChatScreenState();
}

class _ChatScreenState extends State<ChatScreen> {
  final TextEditingController _controller = TextEditingController();
  final ScrollController _scrollController = ScrollController();
  final List<Map<String, String>> messages = [];
  bool isLoading = false;
  final ApiService _api = ApiService();

  /// 🔹 Send message to chatbot
  Future<void> sendMessage() async {
    final userMessage = _controller.text.trim();
    if (userMessage.isEmpty) return;

    setState(() {
      messages.add({'sender': 'user', 'text': userMessage});
      isLoading = true;
    });

    _controller.clear();
    _scrollToBottom();

    try {
      final response = await _api.sendChatMessage(userMessage);
      final botReply = response.data['answer'] ?? "Sorry, I didn’t get that.";

      setState(() {
        messages.add({'sender': 'bot', 'text': botReply});
        isLoading = false;
      });

      _scrollToBottom();
    } catch (e) {
      setState(() {
        messages.add({
          'sender': 'bot',
          'text': "⚠️ Error connecting to server. Please try again.",
        });
        isLoading = false;
      });
    }
  }

  /// 🔹 Scroll smoothly to bottom after message
  void _scrollToBottom() {
    Future.delayed(const Duration(milliseconds: 300), () {
      if (_scrollController.hasClients) {
        _scrollController.animateTo(
          _scrollController.position.maxScrollExtent + 80,
          duration: const Duration(milliseconds: 300),
          curve: Curves.easeOut,
        );
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, constraints) {
        final width = constraints.maxWidth;
        final height = constraints.maxHeight;
        final bool isTablet = width > 600;

        final fontScale = (width / 400).clamp(1.0, 1.6);
        final paddingScale = (width / 400).clamp(1.0, 1.8);

        return Scaffold(
          backgroundColor: const Color(0xffF7F8FC),
          appBar: AppBar(
            backgroundColor: Colors.indigo,
            title: Text(
              "Admission Enquiry Robo",
              style: TextStyle(
                fontWeight: FontWeight.bold,
                fontSize: 18 * fontScale,
              ),
            ),
            centerTitle: true,
          ),
          body: Column(
            children: [
              SizedBox(height: 20),
              // 🤖 Robot animation header
              Container(
                color: Colors.indigo.shade50,
                width: double.infinity,
                padding: EdgeInsets.symmetric(vertical: 12 * paddingScale),
                child: Column(
                  children: [
                    Lottie.asset(
                      'assets/robot hello.json',
                      height: isTablet ? height * 0.25 : 130,
                    ),
                    Text(
                      "Ask me anything about Admission!",
                      style: TextStyle(
                        fontSize: 15 * fontScale,
                        color: Colors.black54,
                      ),
                    ),
                    SizedBox(height: 10 * paddingScale),
                  ],
                ),
              ),

              // 💬 Messages list
              Expanded(
                child: ListView.builder(
                  controller: _scrollController,
                  itemCount: messages.length,
                  padding: EdgeInsets.all(10 * paddingScale),
                  itemBuilder: (context, index) {
                    final msg = messages[index];
                    final isUser = msg['sender'] == 'user';

                    return Align(
                      alignment: isUser
                          ? Alignment.centerRight
                          : Alignment.centerLeft,
                      child: Container(
                        margin: EdgeInsets.symmetric(
                          vertical: 6 * paddingScale,
                          horizontal: 8 * paddingScale,
                        ),
                        padding: EdgeInsets.symmetric(
                          horizontal: 16 * paddingScale,
                          vertical: 10 * paddingScale,
                        ),
                        constraints: BoxConstraints(
                          maxWidth: width * (isTablet ? 0.6 : 0.75),
                        ),
                        decoration: BoxDecoration(
                          color: isUser ? Colors.indigo : Colors.grey.shade200,
                          borderRadius: BorderRadius.only(
                            topLeft: const Radius.circular(16),
                            topRight: const Radius.circular(16),
                            bottomLeft: Radius.circular(isUser ? 16 : 0),
                            bottomRight: Radius.circular(isUser ? 0 : 16),
                          ),
                        ),
                        child: Text(
                          msg['text'] ?? '',
                          style: TextStyle(
                            color: isUser ? Colors.white : Colors.black87,
                            fontSize: 15 * fontScale,
                            height: 1.3,
                          ),
                        ),
                      ),
                    );
                  },
                ),
              ),

              // 🤖 Typing indicator
              if (isLoading)
                Padding(
                  padding: EdgeInsets.all(8.0 * paddingScale),
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.start,
                    crossAxisAlignment: CrossAxisAlignment.center,
                    children: [
                      Flexible(
                        flex: 2,
                        child: Lottie.asset(
                          'assets/Loading Animation (1).json',
                          height: isTablet ? 60 : 40,
                        ),
                      ),
                      const SizedBox(width: 10),
                      Flexible(
                        flex: 3,
                        child: Text(
                          "Robo is typing...",
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(
                            color: Colors.grey,
                            fontSize: 14 * fontScale,
                          ),
                        ),
                      ),
                    ],
                  ),
                ),

              // 📝 Input section
              Container(
                color: Colors.white,
                padding: EdgeInsets.symmetric(
                  horizontal: 10 * paddingScale,
                  vertical: 8 * paddingScale,
                ),
                child: Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: _controller,
                        textInputAction: TextInputAction.send,
                        onSubmitted: (_) => sendMessage(),
                        style: TextStyle(fontSize: 15 * fontScale),
                        decoration: InputDecoration(
                          hintText: "Type your question...",
                          hintStyle: TextStyle(fontSize: 14 * fontScale),
                          border: OutlineInputBorder(
                            borderRadius: BorderRadius.circular(
                              30 * paddingScale,
                            ),
                            borderSide: BorderSide(
                              color: Colors.indigo.shade100,
                            ),
                          ),
                          contentPadding: EdgeInsets.symmetric(
                            horizontal: 20 * paddingScale,
                            vertical: 8 * paddingScale,
                          ),
                        ),
                      ),
                    ),
                    SizedBox(width: 10 * paddingScale),
                    GestureDetector(
                      onTap: sendMessage,
                      child: CircleAvatar(
                        radius: isTablet ? 30 : 25,
                        backgroundColor: Colors.indigo,
                        child: const Icon(Icons.send, color: Colors.white),
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        );
      },
    );
  }
}
