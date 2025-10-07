import 'package:admisionenquiryroboapp/apiservice.dart';
import 'package:flutter/material.dart';
import 'package:dio/dio.dart';
import 'package:intl/intl.dart'; // 📅 for date formatting

class RegisterScreen extends StatefulWidget {
  const RegisterScreen({super.key});

  @override
  State<RegisterScreen> createState() => _RegisterScreenState();
}

class _RegisterScreenState extends State<RegisterScreen> {
  final _formKey = GlobalKey<FormState>();
  final Map<String, dynamic> _formData = {};
  List<dynamic> courses = [];
  bool _loading = false;
  String? selectedCourseId;
  String? selectedCaste; // 🆕 caste dropdown value
  final TextEditingController _dateController = TextEditingController();
  final TextEditingController _messageController = TextEditingController();

  final List<String> casteList = ['General', 'OBC', 'SC', 'ST', 'EWS'];

  @override
  void initState() {
    super.initState();
    fetchCourses();
  }

  Future<void> fetchCourses() async {
    try {
      final response = await ApiService().fetchCourses();
      setState(() {
        courses = response.data ?? [];
      });
    } catch (e) {
      debugPrint("Failed to fetch courses: $e");
    }
  }

  Future<void> _pickDate() async {
    final now = DateTime.now();
    final pickedDate = await showDatePicker(
      context: context,
      initialDate: now,
      firstDate: DateTime(2000),
      lastDate: DateTime(2100),
      builder: (context, child) {
        return Theme(
          data: Theme.of(context).copyWith(
            colorScheme: const ColorScheme.light(
              primary: Colors.deepPurple,
              onPrimary: Colors.white,
              onSurface: Colors.black,
            ),
          ),
          child: child!,
        );
      },
    );
    if (pickedDate != null) {
      setState(() {
        _dateController.text = DateFormat('yyyy-MM-dd').format(pickedDate);
        _formData["Date"] = _dateController.text;
      });
    }
  }

  void _register() async {
    if (!_formKey.currentState!.validate()) return;
    if (selectedCourseId == null) {
      ScaffoldMessenger.of(
        context,
      ).showSnackBar(const SnackBar(content: Text("Please select a course")));
      return;
    }

    _formKey.currentState!.save();
    _formData["Message"] = _messageController.text;
    _formData["CasteCategory"] = selectedCaste ?? '';

    setState(() => _loading = true);
    try {
      final data = {
        "Username": _formData["Username"],
        "Password": _formData["Password"],
        "UserType": "user",
        "Name": _formData["Name"],
        "Email": _formData["Email"],
        "Phone": _formData["Phone"],
        "Place": _formData["Place"],
        "CasteCategory": _formData["CasteCategory"], // 🆕 caste name
        "Course": selectedCourseId,
        "Message": _formData["Message"],
        "Date": _formData["Date"],
        "Status": _formData["Status"],
        "KEAMRank": _formData["KEAMRank"],
        "BoardMarks": _formData["BoardMarks"],
      };

      debugPrint("Register data: $data");

      final res = await ApiService().register(data);
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(res.data['message'] ?? 'Registration successful'),
        ),
      );
      Navigator.pop(context);
    } on DioException catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text("Error: ${e.response?.data ?? e.message}")),
      );
    } finally {
      setState(() => _loading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: LayoutBuilder(
        builder: (context, constraints) {
          bool isTablet = constraints.maxWidth > 600;
          double horizontalPadding = isTablet ? 80 : 20;
          double formWidth = isTablet ? 500 : double.infinity;
          double titleFont = isTablet ? 32 : 26;

          return Container(
            decoration: const BoxDecoration(
              gradient: LinearGradient(
                colors: [Color(0xFF7B1FA2), Color(0xFF9575CD)],
                begin: Alignment.topCenter,
                end: Alignment.bottomCenter,
              ),
            ),
            child: SafeArea(
              child: Center(
                child: SingleChildScrollView(
                  padding: EdgeInsets.symmetric(horizontal: horizontalPadding),
                  child: Column(
                    children: [
                      const SizedBox(height: 30),
                      Text(
                        "Admission Enquiry",
                        style: TextStyle(
                          fontSize: titleFont,
                          fontWeight: FontWeight.bold,
                          color: Colors.white,
                        ),
                      ),
                      const SizedBox(height: 8),
                      const Text(
                        "Register your details below",
                        style: TextStyle(color: Colors.white70, fontSize: 16),
                      ),
                      const SizedBox(height: 30),

                      // 📄 White Card Form
                      Container(
                        width: formWidth,
                        padding: const EdgeInsets.all(20),
                        decoration: BoxDecoration(
                          color: Colors.white,
                          borderRadius: BorderRadius.circular(20),
                          boxShadow: [
                            BoxShadow(
                              color: Colors.black26,
                              blurRadius: 8,
                              offset: const Offset(0, 3),
                            ),
                          ],
                        ),
                        child: Form(
                          key: _formKey,
                          child: Column(
                            children: [
                              _buildTextField("Username", Icons.person_outline),
                              _buildPasswordField("Password", Icons.lock),
                              _buildTextField("Name", Icons.person),
                              _buildTextField("Email", Icons.email),
                              _buildTextField("Phone", Icons.phone),
                              _buildTextField("Place", Icons.location_on),

                              // 🆕 CasteCategory Dropdown
                              DropdownButtonFormField<String>(
                                isExpanded: true,
                                decoration: const InputDecoration(
                                  labelText: "Caste Category",
                                  prefixIcon: Icon(
                                    Icons.group,
                                    color: Colors.deepPurple,
                                  ),
                                  border: OutlineInputBorder(
                                    borderRadius: BorderRadius.all(
                                      Radius.circular(12),
                                    ),
                                  ),
                                ),
                                value: selectedCaste,
                                items: casteList.map((caste) {
                                  return DropdownMenuItem<String>(
                                    value: caste,
                                    child: Text(caste),
                                  );
                                }).toList(),
                                onChanged: (value) {
                                  setState(() {
                                    selectedCaste = value;
                                  });
                                },
                                validator: (value) =>
                                    value == null ? 'Select a caste' : null,
                              ),

                              const SizedBox(height: 12),

                              // ✅ Course Dropdown
                              DropdownButtonFormField<String>(
                                isExpanded: true,
                                decoration: const InputDecoration(
                                  labelText: "Course",
                                  prefixIcon: Icon(
                                    Icons.school,
                                    color: Colors.deepPurple,
                                  ),
                                  border: OutlineInputBorder(
                                    borderRadius: BorderRadius.all(
                                      Radius.circular(12),
                                    ),
                                  ),
                                ),
                                value: selectedCourseId,
                                items: courses.map((course) {
                                  final id = course['id']?.toString() ?? '';
                                  final name =
                                      course['CourseName']?.toString() ??
                                      'Unknown';
                                  return DropdownMenuItem<String>(
                                    value: id,
                                    child: Text(name),
                                  );
                                }).toList(),
                                onChanged: (value) {
                                  setState(() {
                                    selectedCourseId = value;
                                  });
                                },
                                validator: (value) =>
                                    value == null ? 'Select a course' : null,
                              ),

                              const SizedBox(height: 12),

                              // 📝 Larger Message Field
                              TextFormField(
                                controller: _messageController,
                                maxLines: 4,
                                decoration: const InputDecoration(
                                  labelText: "Message",
                                  prefixIcon: Icon(
                                    Icons.message,
                                    color: Colors.deepPurple,
                                  ),
                                  alignLabelWithHint: true,
                                  border: OutlineInputBorder(
                                    borderRadius: BorderRadius.all(
                                      Radius.circular(12),
                                    ),
                                  ),
                                ),
                                validator: (value) =>
                                    (value == null || value.isEmpty)
                                    ? "Enter Message"
                                    : null,
                              ),
                              const SizedBox(height: 12),

                              // 📅 Date Picker Field
                              TextFormField(
                                controller: _dateController,
                                readOnly: true,
                                decoration: const InputDecoration(
                                  labelText: "Date",
                                  prefixIcon: Icon(
                                    Icons.calendar_today,
                                    color: Colors.deepPurple,
                                  ),
                                  border: OutlineInputBorder(
                                    borderRadius: BorderRadius.all(
                                      Radius.circular(12),
                                    ),
                                  ),
                                ),
                                onTap: _pickDate,
                                validator: (value) =>
                                    (value == null || value.isEmpty)
                                    ? "Select a Date"
                                    : null,
                              ),
                              const SizedBox(height: 12),

                              _buildTextField("Status", Icons.bar_chart),
                              _buildTextField("KEAMRank", Icons.grade),
                              _buildTextField("BoardMarks", Icons.score),

                              const SizedBox(height: 25),

                              AnimatedContainer(
                                duration: const Duration(milliseconds: 300),
                                width: double.infinity,
                                height: 50,
                                decoration: BoxDecoration(
                                  borderRadius: BorderRadius.circular(12),
                                  gradient: const LinearGradient(
                                    colors: [
                                      Color(0xFF673AB7),
                                      Color(0xFF9575CD),
                                    ],
                                  ),
                                ),
                                child: ElevatedButton(
                                  onPressed: _loading ? null : _register,
                                  style: ElevatedButton.styleFrom(
                                    backgroundColor: Colors.transparent,
                                    shadowColor: Colors.transparent,
                                    shape: RoundedRectangleBorder(
                                      borderRadius: BorderRadius.circular(12),
                                    ),
                                  ),
                                  child: _loading
                                      ? const CircularProgressIndicator(
                                          color: Colors.white,
                                        )
                                      : const Text(
                                          "Register",
                                          style: TextStyle(
                                            fontSize: 18,
                                            fontWeight: FontWeight.bold,
                                            color: Colors.white,
                                          ),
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
              ),
            ),
          );
        },
      ),
    );
  }

  Widget _buildTextField(String key, IconData icon) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: TextFormField(
        decoration: InputDecoration(
          labelText: key,
          prefixIcon: Icon(icon, color: Colors.deepPurple),
          border: const OutlineInputBorder(
            borderRadius: BorderRadius.all(Radius.circular(12)),
          ),
        ),
        validator: (value) =>
            (value == null || value.isEmpty) ? "Enter $key" : null,
        onSaved: (v) => _formData[key] = v ?? '',
      ),
    );
  }

  Widget _buildPasswordField(String key, IconData icon) {
    bool obscureText = true;
    return StatefulBuilder(
      builder: (context, setLocalState) {
        return Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: TextFormField(
            obscureText: obscureText,
            decoration: InputDecoration(
              labelText: key,
              prefixIcon: Icon(icon, color: Colors.deepPurple),
              border: const OutlineInputBorder(
                borderRadius: BorderRadius.all(Radius.circular(12)),
              ),
              suffixIcon: IconButton(
                icon: Icon(
                  obscureText ? Icons.visibility_off : Icons.visibility,
                  color: Colors.deepPurple,
                ),
                onPressed: () {
                  setLocalState(() {
                    obscureText = !obscureText;
                  });
                },
              ),
            ),
            validator: (value) {
              if (value == null || value.isEmpty) {
                return "Enter $key";
              }
              if (value.length < 6) {
                return "Password must be at least 6 characters";
              }
              return null;
            },
            onSaved: (v) => _formData[key] = v ?? '',
          ),
        );
      },
    );
  }
}
