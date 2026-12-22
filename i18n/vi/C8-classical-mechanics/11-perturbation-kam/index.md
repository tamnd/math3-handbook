---
title: "Lý thuyết nhiễu và KAM"
source: content/C8-classical-mechanics/11-perturbation-kam/index.md
source_hash: "2dd26dee"
translator: agent
reviewed_by: ""
---

Mỗi giây một lần, hãy kích một bánh xe không ma sát, luôn với cùng một lực theo cùng một hướng. Tác dụng làm quay phụ thuộc vào góc của bánh xe. Liệu nó có quay nhanh mãi lên không? Quy tắc chỉ là một dòng đại số, và @fig:kam-opening cho thấy nó làm gì.

::: figure fig:kam-opening {fig=c8-kam-opening width=0.75}
Rôto bị kích với $K = 0.97$: góc $q$ và động lượng $p$ trước mỗi cú kích, với nhiều điểm xuất phát. Các đường cong kín và các đường tròn gợn sóng cho thấy trật tự, còn các miền xám cho thấy hỗn loạn. Hai đường cong màu nhấn là các đường tròn đi vòng quanh cả mặt trụ, có tần số vàng và được tìm bằng tính toán. Không quỹ đạo nào cắt qua được chúng.
:::

Khi không có các cú kích, bánh xe là một hệ khả tích, và Chương 10 mô tả nó đầy đủ. Khi các cú kích nhỏ, nó chỉ gần một hệ khả tích. Suốt hai trăm năm các nhà thiên văn gặp cùng bài toán này trên bầu trời: các hành tinh làm nhiễu nhau một chút, và không ai biết các ảnh hưởng nhỏ có cộng dồn lại không. Chương này có hai câu trả lời. Phép trung bình hóa cho biết điều gì xảy ra trong một thời gian dài nhưng có hạn. Định lý của Kolmogorov, Arnold và Moser nói rằng phần lớn các xuyến bất biến tồn tại mãi mãi.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một hệ gần một hệ khả tích, và giải thích vì sao một chuỗi lũy thừa theo $\varepsilon$ có thể thất bại;
- lấy trung bình một dao động nhanh, và cho một chặn của sai số;
- giải thích vì sao một con lắc bị rung nhanh có thể đứng ngược;
- dùng biến tác dụng làm một bất biến đoạn nhiệt;
- giải phương trình đồng điều, và tìm các mẫu số nhỏ của nó;
- quyết định xem một vectơ tần số có là Diophantus không, và tính một chuỗi Lindstedt;
- phát biểu định lý KAM cùng với các giả thiết của nó, và nói nó không khẳng định điều gì;
- mô phỏng rôto bị kích, và ước lượng độ rộng của một cộng hưởng.

## Kiến thức cần có

Từ Chương 10 bạn cần các biến tác dụng-góc (@thm:larn-action-angle), ánh xạ tần số (@def:larn-frequency-map) và các quỹ đạo trù mật trên xuyến (@prop:larn-weyl). Từ Chương 9 bạn cần các hàm sinh (@prop:hjac-generating), và từ Chương 7 định lý Liouville (@thm:hmec-liouville). Chương 4 cho con lắc có trụ chuyển động (@eq:sosc-pivot). Từ N4 bạn cần bất đẳng thức Gronwall (@cor:dep-gronwall-affine) và sự thác triển nghiệm (@thm:exu-blowup). Từ N3 bạn cần sự hội tụ đều (@prop:nsp-m-test) và định lý Stone-Weierstrass phức (@thm:sw-complex), và từ N2 các tập có độ đo không (@rem:mult-measure-zero).
