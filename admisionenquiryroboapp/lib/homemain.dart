import 'package:admisionenquiryroboapp/apiservice.dart';
import 'package:admisionenquiryroboapp/chatbot.dart';
import 'package:admisionenquiryroboapp/home.dart';
import 'package:admisionenquiryroboapp/login.dart';
import 'package:flutter/material.dart';
import 'package:lottie/lottie.dart';

class IndexScreenn extends StatefulWidget {
  final String username; // ✅ coming from login response

  const IndexScreenn({super.key, required this.username});

  @override
  State<IndexScreenn> createState() => _IndexScreennState();
}

class _IndexScreennState extends State<IndexScreenn> {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: LayoutBuilder(
        builder: (context, constraints) {
          final size = MediaQuery.of(context).size;
          final isTablet = size.width > 600;
          final isLarge = size.width > 900;

          final double titleSize = isLarge
              ? 38
              : isTablet
              ? 30
              : 24;
          final double subtitleSize = isLarge
              ? 20
              : isTablet
              ? 17
              : 15;
          final double buttonHeight = isTablet ? 65 : 55;
          final double lottieHeight = isTablet ? 350 : 250;

          return Container(
            decoration: const BoxDecoration(
              gradient: LinearGradient(
                colors: [Color(0xFF6A11CB), Color(0xFF2575FC)],
                begin: Alignment.topCenter,
                end: Alignment.bottomCenter,
              ),
            ),
            child: SafeArea(
              child: Center(
                child: SingleChildScrollView(
                  child: ConstrainedBox(
                    constraints: BoxConstraints(
                      maxWidth: isLarge ? 700 : double.infinity,
                    ),
                    child: Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 24),
                      child: Column(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                          // 👤 Username + Logout
                          Row(
                            mainAxisAlignment: MainAxisAlignment.spaceBetween,
                            children: [
                              Text(
                                "Hello, ${widget.username}",
                                style: const TextStyle(
                                  color: Colors.white,
                                  fontSize: 18,
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              IconButton(
                                icon: const Icon(
                                  Icons.logout,
                                  color: Colors.white,
                                ),
                                onPressed: _logout,
                              ),
                            ],
                          ),

                          SizedBox(height: isTablet ? 30 : 20),

                          // 🤖 Robot Animation
                          Lottie.asset(
                            'assets/RobotSaludando.json',
                            height: lottieHeight,
                          ),

                          SizedBox(height: isTablet ? 40 : 20),

                          // 🏫 App Title
                          Column(
                            children: [
                              Text(
                                "Admission Enquiry Robo",
                                style: TextStyle(
                                  color: Colors.white,
                                  fontSize: titleSize,
                                  fontWeight: FontWeight.bold,
                                  letterSpacing: 1.2,
                                ),
                                textAlign: TextAlign.center,
                              ),
                              const SizedBox(height: 8),
                              Text(
                                "Your Smart Admission Assistant 🤖",
                                style: TextStyle(
                                  color: Colors.white70,
                                  fontSize: subtitleSize,
                                ),
                                textAlign: TextAlign.center,
                              ),
                            ],
                          ),

                          SizedBox(height: isTablet ? 50 : 40),

                          // 🔘 Buttons
                          Column(
                            children: [
                              _buildButton(
                                icon: Icons.chat_bubble_outline,
                                text: "Chat with Robo",
                                color1: const Color(0xFF00B4DB),
                                color2: const Color(0xFF0083B0),
                                onTap: () {
                                  Navigator.push(
                                    context,
                                    MaterialPageRoute(
                                      builder: (_) => const ChatScreen(),
                                    ),
                                  );
                                },
                                height: buttonHeight,
                              ),
                              const SizedBox(height: 20),
                              _buildButton(
                                icon: Icons.home_outlined,
                                text: "Go to Home Enquiry",
                                color1: const Color(0xFFB24592),
                                color2: const Color(0xFFF15F79),
                                onTap: () {
                                  Navigator.push(
                                    context,
                                    MaterialPageRoute(
                                      builder: (_) => const HomeScreen(),
                                    ),
                                  );
                                },
                                height: buttonHeight,
                              ),
                            ],
                          ),

                          SizedBox(height: isTablet ? 50 : 30),

                          const Text(
                            "© 2025 Admission Enquiry Robo App",
                            style: TextStyle(
                              color: Colors.white54,
                              fontSize: 13,
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
                ),
              ),
            ),
          );
        },
      ),
    );
  }

  /// 🔹 Logout Confirmation
  void _logout() {
    showDialog(
      context: context,
      builder: (_) => AlertDialog(
        title: const Text("Logout"),
        content: const Text("Are you sure you want to logout?"),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text("Cancel"),
          ),
          TextButton(
            onPressed: () {
              Navigator.pop(context);
              Navigator.pushAndRemoveUntil(
                context,
                MaterialPageRoute(builder: (_) => const LoginScreen()),
                (route) => false,
              );
            },
            child: const Text("Logout"),
          ),
        ],
      ),
    );
  }

  /// 🔹 Reusable Button Widget
  Widget _buildButton({
    required IconData icon,
    required String text,
    required Color color1,
    required Color color2,
    required VoidCallback onTap,
    required double height,
  }) {
    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(30),
      child: Container(
        height: height,
        width: double.infinity,
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(30),
          gradient: LinearGradient(
            colors: [color1, color2],
            begin: Alignment.centerLeft,
            end: Alignment.centerRight,
          ),
          boxShadow: [
            BoxShadow(
              color: color2.withOpacity(0.3),
              blurRadius: 10,
              offset: const Offset(0, 5),
            ),
          ],
        ),
        child: Row(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(icon, color: Colors.white),
            const SizedBox(width: 10),
            Text(
              text,
              style: const TextStyle(
                color: Colors.white,
                fontSize: 18,
                fontWeight: FontWeight.bold,
                letterSpacing: 0.5,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
