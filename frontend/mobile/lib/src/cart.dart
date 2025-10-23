import 'package:flutter/material.dart';

class CartPage extends StatefulWidget {
  const CartPage({Key? key}) : super(key: key);

  @override
  State<CartPage> createState() => _CartPageState();
}

class _CartPageState extends State<CartPage> {
  // ตัวอย่างข้อมูลสินค้าในตะกร้า
  final List<String> cartItems = ['เสื้อยืด', 'กางเกงยีนส์', 'หมวก'];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('ตะกร้าสินค้า'),  // ชื่อแถบด้านบน
      ),
      body: cartItems.isEmpty  // ตรวจสอบว่ามีสินค้าหรือไม่
          ? const Center(
              child: Text('ไม่มีสินค้าในตะกร้า'),  // ถ้าไม่มีสินค้าในตะกร้า
            )
          : ListView.builder(  // ถ้ามีสินค้าให้แสดงรายการ
              itemCount: cartItems.length,  // จำนวนสินค้าทั้งหมดในตะกร้า
              itemBuilder: (context, index) {
                return ListTile(
                  title: Text(cartItems[index]),  // แสดงชื่อสินค้าที่ตำแหน่งนั้น
                  trailing: IconButton(  // ปุ่มลบ
                    icon: const Icon(Icons.delete),
                    onPressed: () {
                      setState(() {
                        cartItems.removeAt(index);  // ลบสินค้าตาม index
                      });
                    },
                  ),
                );
              },
            ),
    );
  }
}
