import 'package:dio/dio.dart';
import 'package:flutter/material.dart';
import 'package:lottie/lottie.dart';
import '../apiservice.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final TextEditingController _controller = TextEditingController();
  final List<Map<String, dynamic>> _messages = [];
  bool _loading = false;
  final ApiService _api = ApiService();
  final ScrollController _scrollController = ScrollController();

  /// Send message to chatbot
  void _sendMessage() async {
    if (_controller.text.trim().isEmpty) return;
    final userMessage = _controller.text.trim();

    setState(() {
      _messages.add({"sender": "user", "text": userMessage});
      _controller.clear();
      _loading = true;
    });

    // Auto-scroll to bottom after user message
    _scrollToBottom();

    try {
      final response = await _api.sendEnquiry(userMessage);
      final botReply = response.data['answer'] ?? "I'm here to assist you!";

      setState(() {
        _messages.add({"sender": "bot", "text": botReply});
      });

      _scrollToBottom();
    } on DioException catch (e) {
      setState(() {
        _messages.add({
          "sender": "bot",
          "text": "Oops! Something went wrong: ${e.message}",
        });
      });

      _scrollToBottom();
    } finally {
      setState(() => _loading = false);
    }
  }

  /// Scroll chat list to bottom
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
        final double width = constraints.maxWidth;
        final double height = constraints.maxHeight;
        final bool isTablet = width > 600;

        final double fontScale = (width / 400).clamp(1.0, 1.8);
        final double paddingScale = (width / 400).clamp(1.0, 2.0);

        return Scaffold(
          backgroundColor: const Color(0xFFF5F3FF),
          resizeToAvoidBottomInset:
              true, // ensures keyboard pushes UI instead of overflowing
          appBar: AppBar(
            title: Text(
              "Admission Enquiry Robo",
              style: TextStyle(
                fontSize: 18 * fontScale,
                fontWeight: FontWeight.w600,
              ),
            ),
            backgroundColor: Colors.deepPurple,
            centerTitle: true,
            elevation: 3,
          ),
          body: SafeArea(
            child: Column(
              children: [
                // 🤖 Header Robot Section
                Container(
                  color: Colors.deepPurple.shade50,
                  width: double.infinity,
                  padding: EdgeInsets.symmetric(vertical: 16 * paddingScale),
                  child: Column(
                    children: [
                      Lottie.asset(
                        'assets/THNOkGgv3C.json',
                        height: isTablet ? height * 0.25 : 160,
                      ),
                      Text(
                        "Hello! I’m your Admission Assistant 🤖",
                        style: TextStyle(
                          fontSize: 16 * fontScale,
                          color: Colors.deepPurple.shade700,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                      SizedBox(height: 6 * paddingScale),
                      Text(
                        "Ask me about courses, admissions, or eligibility!",
                        style: TextStyle(
                          color: Colors.black54,
                          fontSize: 13 * fontScale,
                        ),
                        textAlign: TextAlign.center,
                      ),
                    ],
                  ),
                ),

                // 💬 Chat List Section
                Expanded(
                  child: Container(
                    padding: EdgeInsets.all(16 * paddingScale),
                    child: ListView.builder(
                      controller: _scrollController,
                      reverse: false,
                      shrinkWrap: true,
                      physics: const BouncingScrollPhysics(),
                      itemCount: _messages.length,
                      itemBuilder: (context, index) {
                        final msg = _messages[index];
                        final isUser = msg['sender'] == 'user';

                        return Align(
                          alignment: isUser
                              ? Alignment.centerRight
                              : Alignment.centerLeft,
                          child: Container(
                            margin: EdgeInsets.symmetric(
                              vertical: 6 * paddingScale,
                            ),
                            padding: EdgeInsets.all(12 * paddingScale),
                            constraints: BoxConstraints(
                              maxWidth: width * (isTablet ? 0.6 : 0.75),
                            ),
                            decoration: BoxDecoration(
                              color: isUser
                                  ? Colors.deepPurple
                                  : Colors.deepPurple.shade100,
                              borderRadius: BorderRadius.only(
                                topLeft: const Radius.circular(16),
                                topRight: const Radius.circular(16),
                                bottomLeft: Radius.circular(isUser ? 16 : 0),
                                bottomRight: Radius.circular(isUser ? 0 : 16),
                              ),
                              boxShadow: const [
                                BoxShadow(
                                  color: Colors.black12,
                                  blurRadius: 4,
                                  offset: Offset(2, 2),
                                ),
                              ],
                            ),
                            child: Text(
                              msg['text'] ?? '',
                              style: TextStyle(
                                color: isUser ? Colors.white : Colors.black87,
                                fontSize: 15 * fontScale,
                                height: 1.4,
                              ),
                            ),
                          ),
                        );
                      },
                    ),
                  ),
                ),

                // ⌨️ Typing Animation
                if (_loading)
                  Padding(
                    padding: EdgeInsets.only(
                      left: 16 * paddingScale,
                      bottom: 8 * paddingScale,
                      top: 4 * paddingScale,
                    ),
                    child: Row(
                      children: [
                        Lottie.asset(
                          'assets/Loading Animation (1).json',
                          height: isTablet ? 60 : 40,
                        ),
                        Text(
                          "Robo is typing...",
                          style: TextStyle(
                            color: Colors.grey.shade600,
                            fontSize: 14 * fontScale,
                          ),
                        ),
                      ],
                    ),
                  ),

                // ✏️ Input Section
                SafeArea(
                  top: false,
                  child: Container(
                    padding: EdgeInsets.symmetric(
                      horizontal: 12 * paddingScale,
                      vertical: 10 * paddingScale,
                    ),
                    decoration: const BoxDecoration(
                      color: Colors.white,
                      boxShadow: [
                        BoxShadow(color: Colors.black12, blurRadius: 6),
                      ],
                    ),
                    child: Row(
                      children: [
                        // Text input
                        Expanded(
                          child: TextField(
                            controller: _controller,
                            textInputAction: TextInputAction.send,
                            onSubmitted: (_) => _sendMessage(),
                            style: TextStyle(fontSize: 15 * fontScale),
                            decoration: InputDecoration(
                              hintText: "Type your question...",
                              hintStyle: TextStyle(fontSize: 14 * fontScale),
                              filled: true,
                              fillColor: Colors.grey.shade100,
                              border: OutlineInputBorder(
                                borderRadius: BorderRadius.circular(
                                  12 * paddingScale,
                                ),
                                borderSide: BorderSide.none,
                              ),
                              contentPadding: EdgeInsets.symmetric(
                                horizontal: 12 * paddingScale,
                                vertical: 10 * paddingScale,
                              ),
                            ),
                          ),
                        ),

                        // Send button
                        SizedBox(width: 8 * paddingScale),
                        AnimatedSwitcher(
                          duration: const Duration(milliseconds: 300),
                          transitionBuilder:
                              (Widget child, Animation<double> animation) =>
                                  ScaleTransition(
                                    scale: animation,
                                    child: child,
                                  ),
                          child: _loading
                              ? const SizedBox(
                                  height: 30,
                                  width: 30,
                                  child: CircularProgressIndicator(
                                    strokeWidth: 2,
                                    color: Colors.deepPurple,
                                  ),
                                )
                              : IconButton(
                                  key: const ValueKey("send_btn"),
                                  iconSize: isTablet ? 36 : 28,
                                  onPressed: _sendMessage,
                                  icon: const Icon(
                                    Icons.send,
                                    color: Colors.deepPurple,
                                  ),
                                ),
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ),
        );
      },
    );
  }
}
