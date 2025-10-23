import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

void main() {
  runApp(const FoodieFinderApp());
}

class FoodieFinderApp extends StatelessWidget {
  const FoodieFinderApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Foodie Finder',
      home: FoodieFinderScreen(),
    );
  }
}

class FoodieFinderScreen extends StatefulWidget {
  const FoodieFinderScreen({super.key});

  @override
  State<FoodieFinderScreen> createState() => _FoodieFinderScreenState();
}

class _FoodieFinderScreenState extends State<FoodieFinderScreen> {
  final List<String> provinces = [
    "กรุงเทพมหานคร", "กระบี่", "กาญจนบุรี", "กาฬสินธุ์", "กำแพงเพชร",
    "ขอนแก่น", "จันทบุรี", "ฉะเชิงเทรา", "ชลบุรี", "ชัยนาท", "ชัยภูมิ",
    "ชุมพร", "เชียงใหม่", "เชียงราย", "ตรัง", "ตราด", "นครนายก", "นครปฐม",
    "นครราชสีมา", "นครศรีธรรมราช", "นราธิวาส", "หนองคาย", "หนองบัวลำภู",
    "บุรีรัมย์", "ประจวบคีรีขันธ์", "ปทุมธานี", "ปราจีนบุรี", "ปัตตานี",
    "พะเยา", "พังงา", "พัทลุง", "พิจิตร", "พิษณุโลก", "เพชรบุรี",
    "เพชรบูรณ์", "แม่ฮ่องสอน", "ยโสธร", "ระนอง", "ระยอง", "ราชบุรี",
    "ลพบุรี", "ลำปาง", "ลำพูน", "เลย", "ศรีสะเกษ", "สกลนคร", "สงขลา",
    "สตูล", "สมุทรปราการ", "สมุทรสงคราม", "สมุทรสาคร", "สระแก้ว",
    "สระบุรี", "สิงห์บุรี", "สุโขทัย", "สุพรรณบุรี", "สุราษฎร์ธานี",
    "สุรินทร์", "อ่างทอง", "อำนาจเจริญ", "อุดรธานี", "อุตรดิตถ์", "อุทัยธานี"
  ];

  final Map<String, Map<String, double>> foodMenu = {
    "ไทย": {
      "ส้มตำ": 50,
      "ข้าวเหนียวหมูปิ้ง": 80,
      "ต้มยำกุ้ง": 60,
      "แกงเขียวหวาน": 100,
      "ผัดไทย": 70,
    },
    "ญี่ปุ่น": {
      "ทาโกยากิ": 90,
      "โอเด้ง": 100,
      "ซูชิแซลมอน": 150,
      "ราเมง": 130,
      "ข้าวหน้าปลาไหล": 180,
    },
    "จีน": {
      "เป็ดย่าง": 150,
      "ข้าวมันไก่": 90,
      "บะหมี่เป็ดย่าง": 130,
      "เกี๊ยวน้ำ": 80,
      "หมูหัน": 200,
    },
  };

  String? selectedFoodType;
  String? selectedFoodItem;
  double? basePrice;
  double? chosenPrice;

  String? selectedProvinceFrom;
  String? selectedProvinceTo;

  bool loading = false;
  String error = '';

  // ผลลัพธ์จาก API
  String? resultFoodItem;
  double? resultBasePrice;
  double? resultChosenPrice;
  double? resultDistance;
  double? resultReviewScore;

  // ฟังก์ชั่นเชื่อมต่อกับ API
  Future<void> _submit() async {
    setState(() {
      error = '';
      loading = true;
      resultFoodItem = null;
    });

    if (selectedFoodType == null ||
        selectedFoodItem == null ||
        chosenPrice == null ||
        selectedProvinceFrom == null ||
        selectedProvinceTo == null) {
      setState(() {
        error = 'กรุณากรอกข้อมูลให้ครบทุกช่อง';
        loading = false;
      });
      return;
    }

    if (chosenPrice! < basePrice!) {
      setState(() {
        error = 'ราคาที่เลือกต้องไม่น้อยกว่าราคาพื้นฐาน $basePrice บาท';
        loading = false;
      });
      return;
    }

    if (selectedProvinceFrom == selectedProvinceTo) {
      setState(() {
        error = 'จังหวัดต้นทางและปลายทางต้องไม่เหมือนกัน';
        loading = false;
      });
      return;
    }

    final url = Uri.parse('http://localhost:8000/api/recommend'); // สำหรับ iOS Simulator หรืออุปกรณ์จริง

    final body = json.encode({
      'food_type': selectedFoodType,
      'food_item': selectedFoodItem,
      'adjusted_price': chosenPrice!.toDouble(),
      'province_from': selectedProvinceFrom,
      'province_to': selectedProvinceTo,
    });

    try {
      final response = await http.post(
        url,
        headers: {'Content-Type': 'application/json'},
        body: body,
      );

      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        if (data['status'] == true) {
          setState(() {
            resultFoodItem = data['food_item'];
            resultBasePrice = (data['base_price'] as num).toDouble();
            resultChosenPrice = (data['chosen_price'] as num).toDouble();
            resultDistance = (data['calculated_distance'] as num).toDouble();
            resultReviewScore = (data['review_score'] as num).toDouble();
            loading = false;
          });
        } else {
          setState(() {
            error = data['error'] ?? 'เกิดข้อผิดพลาดจากระบบ';
            loading = false;
          });
        }
      } else {
        setState(() {
          error = 'ผิดพลาด: ${response.statusCode}';
          loading = false;
        });
      }
    } catch (e) {
      setState(() {
        error = 'เกิดข้อผิดพลาด: $e';
        loading = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Foodie Finder')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [
            DropdownButtonFormField<String>(
              decoration: const InputDecoration(labelText: 'ประเภทอาหาร'),
              value: selectedFoodType,
              items: foodMenu.keys
                  .map((type) => DropdownMenuItem(value: type, child: Text(type)))
                  .toList(),
              onChanged: (val) {
                setState(() {
                  selectedFoodType = val;
                  selectedFoodItem = null;
                  basePrice = null;
                  chosenPrice = null;
                });
              },
            ),
            if (selectedFoodType != null)
              DropdownButtonFormField<String>(
                decoration: const InputDecoration(labelText: 'เลือกเมนูอาหาร'),
                value: selectedFoodItem,
                items: foodMenu[selectedFoodType]!.entries
                    .map((e) => DropdownMenuItem(
                        value: e.key,
                        child: Text('${e.key} — ราคา ${e.value} บาท')))
                    .toList(),
                onChanged: (val) {
                  setState(() {
                    selectedFoodItem = val;
                    basePrice = foodMenu[selectedFoodType]![val!]!;
                    chosenPrice = basePrice;
                  });
                },
              ),
            if (selectedFoodItem != null)
              TextFormField(
                decoration: InputDecoration(
                  labelText: 'เลือกราคา (ขั้นต่ำคือ $basePrice บาท)',
                ),
                keyboardType: TextInputType.number,
                initialValue: basePrice?.toString(),
                onChanged: (val) {
                  double? price = double.tryParse(val);
                  if (price != null) {
                    setState(() {
                      chosenPrice = price;
                    });
                  }
                },
              ),
            const SizedBox(height: 20),
            DropdownButtonFormField<String>(
              decoration: const InputDecoration(labelText: 'จังหวัดต้นทาง'),
              value: selectedProvinceFrom,
              items: provinces
                  .map((p) => DropdownMenuItem(value: p, child: Text(p)))
                  .toList(),
              onChanged: (val) {
                setState(() {
                  selectedProvinceFrom = val;
                });
              },
            ),
            DropdownButtonFormField<String>(
              decoration: const InputDecoration(labelText: 'จังหวัดปลายทาง'),
              value: selectedProvinceTo,
              items: provinces
                  .map((p) => DropdownMenuItem(value: p, child: Text(p)))
                  .toList(),
              onChanged: (val) {
                setState(() {
                  selectedProvinceTo = val;
                });
              },
            ),
            const SizedBox(height: 20),
            if (error.isNotEmpty)
              Text(error, style: const TextStyle(color: Colors.red)),
            ElevatedButton(
              onPressed: loading ? null : _submit,
              child: loading
                  ? const SizedBox(
                      width: 24,
                      height: 24,
                      child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2),
                    )
                  : const Text('คำนวณ'),
            ),
            const SizedBox(height: 30),
            if (resultFoodItem != null)
              Card(
                elevation: 3,
                child: Padding(
                  padding: const EdgeInsets.all(16),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text('ผลลัพธ์การคำนวณ', style: Theme.of(context).textTheme.titleLarge),
                      const SizedBox(height: 10),
                      Text('ประเภทอาหาร: $selectedFoodType'),
                      Text('เมนูที่เลือก: $resultFoodItem'),
                      Text('ราคาพื้นฐาน: ${resultBasePrice?.toStringAsFixed(2)} บาท'),
                      Text('ราคาที่เลือก: ${resultChosenPrice?.toStringAsFixed(2)} บาท'),
                      Text('ระยะทาง: ${resultDistance?.toStringAsFixed(2)} กม.'),
                      Text('คะแนนรีวิว: ${resultReviewScore?.toStringAsFixed(1)} / 10'),
                    ],
                  ),
                ),
              ),
          ],
        ),
      ),
    );
  }
}
