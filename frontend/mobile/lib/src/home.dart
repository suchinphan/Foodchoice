import 'package:flutter/material.dart';

class HomePage extends StatefulWidget {
  const HomePage({Key? key}) : super(key: key);

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  int _counter = 0; // ตัวแปรที่เก็บค่า

  // ฟังก์ชันเพิ่มค่า _counter
  void _incrementCounter() {
    setState(() {
      _counter++;  // เพิ่มค่า _counter ขึ้น 1
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Simple Stateful Page'), // ชื่อหน้า AppBar
      ),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,  // จัดตำแหน่งให้อยู่กลาง
          children: [
            const Text('You have pushed the button this many times:'),  // ข้อความ
            Text(
              '$_counter',  // แสดงค่าของ _counter
              style: Theme.of(context).textTheme.headlineMedium,  // ใช้ธีมเพื่อทำให้ข้อความใหญ่ขึ้น
            ),
          ],
        ),
      ),
      floatingActionButton: FloatingActionButton(
        onPressed: _incrementCounter,  // เมื่อกดปุ่มจะเรียกฟังก์ชัน _incrementCounter
        child: const Icon(Icons.add),  // ไอคอนเครื่องหมายบวก
      ),
    );
  }
}
