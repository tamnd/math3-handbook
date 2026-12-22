---
title: "Ghi chú"
source: content/A9-lie-algebras/07-root-systems/notes.md
source_hash: "9f0aa007"
translator: agent
reviewed_by: ""
---

## Lịch sử

Killing phân loại các đại số Lie đơn trong một loạt bài báo bắt đầu từ năm 1888 [@killing1888]. Các số nguyên mà ta viết là $\langle\beta, \alpha\rangle$ nằm trong bài báo thứ hai [@killing1888b], và đại số $G_2$ cũng vậy, đại số đầu tiên nằm ngoài các dãy cổ điển. @exr:rsys-killing-g2 xét hạng $2$ với các số nguyên này. Hawkins kể lại lịch sử trong [@hawkins2000].

Các phép phản xạ về sau trở thành một chủ đề riêng. Coxeter nghiên cứu các nhóm rời rạc do các phép phản xạ sinh ra trong mọi số chiều [@coxeter1934], và @exr:rsys-coxeter là trường hợp của mặt phẳng. Các tiên đề của một hệ nghiệm theo dạng của @def:rsys-root-system là các tiên đề của Bourbaki [@bourbaki1968]. Bourbaki không giả thiết (R2) lúc đầu, và gọi các hệ nghiệm có (R2) là thu gọn. Cách đánh số các nghiệm đơn, với $\alpha_1$ ngắn trong $G_2$, cũng lấy từ sách này. Các chữ cái cho các loại thì cũ hơn. Chúng có từ Killing, và Cartan thay đổi ký hiệu của ông một chút [@coleman1989]. Chẳng hạn, $G_2$ là IIC trong ký hiệu của Killing.

## Đi tiếp từ đây

Chương 8 nghiên cứu nhóm mà các phép phản xạ $s_\alpha$ sinh ra. Nó tác động lên các buồng, và điều này giải thích số các buồng. Chương 9 gom các số nguyên $\langle\alpha_i, \alpha_j\rangle$ của một cơ sở nghiệm vào một ma trận, phân loại các hệ nghiệm bất khả quy và trở lại các đại số Lie. Trong các Chương 11 và 12 buồng cơ bản và dàn nghiệm mô tả các trọng của mọi môđun.

Trong Mathlib [@mathlib2026] một `RootPairing` có các nghiệm và các đối nghiệm trong hai môđun, trên một vành giao hoán bất kỳ. Các điều kiện `RootPairing.IsRootSystem`, `RootPairing.IsCrystallographic` và `RootPairing.IsReduced` tương ứng với phần về không gian sinh của (R1), cho các nghiệm và các đối nghiệm, với (R4) và với (R2). Các nghiệm của một đại số Lie là `LieAlgebra.IsKilling.rootSystem`, và @thm:rsys-simple-irreducible là `LieAlgebra.IsKilling.isSimple_iff_isIrreducible`. Các cơ sở nghiệm là `RootPairing.Base`, và `RootPairing.nonempty_base` nói rằng chúng tồn tại. Tương ứng giữa các cơ sở nghiệm và các buồng, và danh sách hạng $2$ theo dạng của @thm:rsys-rank-two, chưa có trong Mathlib.

## Sách khác

[@humphreys1972, Chapter III] có cùng các tiên đề và trình bày trong một chương các chủ đề của các Chương 7, 8 và 9 của chúng tôi. [@erdmannwildon2006, Chapter 11] trình bày cùng nội dung một cách chậm rãi, với các hình trong mặt phẳng. [@serre1966] thì ngắn, và nó bắt đầu từ các phép phản xạ mà không có tích trong.
