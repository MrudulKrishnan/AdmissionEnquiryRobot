import 'package:dio/dio.dart';

class ApiService {
  static const String baseUrl = "http://192.168.1.64:5000/";

  final Dio _dio = Dio(
    BaseOptions(
      baseUrl: baseUrl,
      connectTimeout: const Duration(seconds: 10),
      receiveTimeout: const Duration(seconds: 10),
      headers: {'Accept': 'application/json'},
    ),
  );

  /// 🔹 User Login
  Future<Response> login(String email, String password) async {
    try {
      return await _dio.post(
        'UserLoginApi/',
        data: {'username': email, 'password': password},
      );
    } on DioException catch (e) {
      throw Exception("Login failed: ${e.response?.data ?? e.message}");
    }
  }

  /// 🔹 Fetch All Courses
  Future<Response> fetchCourses() async {
    try {
      return await _dio.get('ViewCourseApi/');
    } on DioException catch (e) {
      throw Exception("Failed to fetch courses: ${e.message}");
    }
  }

  /// 🔹 Register New User
  Future<Response> register(Map<String, dynamic> data) async {
    try {
      return await _dio.post('UserRegApi/', data: data);
    } on DioException catch (e) {
      throw Exception("Registration failed: ${e.message}");
    }
  }

  /// 🔹 Chatbot / Enquiry API
  Future<Response> sendEnquiry(String message) async {
    try {
      return await _dio.post(
        'ChatbotApi/',
        data: {'question': message},
        options: Options(headers: {'Content-Type': 'application/json'}),
      );
    } on DioException catch (e) {
      throw Exception("Chatbot API error: ${e.message}");
    }
  }

  Future<Response> sendChatMessage(String message) async {
    try {
      return await _dio.post(
        'GeminiChatbotApi/',
        data: {'question': message},
        options: Options(headers: {'Content-Type': 'application/json'}),
      );
    } on DioException catch (e) {
      throw Exception("Chatbot API error: ${e.message}");
    }
  }

  Future<Response> fetchProfile() async {
    try {
      return await _dio.get('UserProfileApi/');
    } on DioException catch (e) {
      throw Exception("Failed to fetch profile: ${e.message}");
    }
  }
}
