---
title: Ghi chú
source: content/T4-elliptic-curves/05-two-descent/notes.md
source_hash: "4d045532"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương pháp xuống thang của Fermat, mà ông dùng để chứng tỏ rằng không tam giác vuông nào có các cạnh hữu tỉ lại có diện tích là một số chính phương, là tổ tiên của chương này. Weil lần theo nó từ các bức thư của Fermat qua Euler và Lagrange [@weil1984]. Theo ngôn ngữ hiện đại, Fermat đã tính một phép xuống thang trên $E_1$, như trong @prop:tdsc-x3-minus-x.

Ernst Selmer nghiên cứu các đường bậc ba $ax^3 + by^3 + cz^3 = 0$ bằng phép xuống thang và tính những bảng lớn [@selmer1951]. Ông phát hiện rằng $3x^3 + 4y^3 + 5z^3 = 0$ có điểm ở mọi nơi theo nghĩa địa phương nhưng không có điểm nào trên $\mathbb{Q}$. Lind và Reichardt đã tìm ra phương trình bậc bốn $2w^2 = u^4 - 17v^4$ có cùng tính chất đó sớm hơn một thập kỷ. Cassels nghiên cứu nhóm các phủ như vậy và đưa ra chữ Ш để ký hiệu nó. Cuốn sách ngắn của ông phát triển lý thuyết ở mức của chương này [@cassels1991].

Birch và Swinnerton-Dyer lập trình phép xuống thang 2 trên máy tính EDSAC 2 ở Cambridge [@birch1963]. Các bảng hạng của họ, đặt cạnh các số đếm điểm modulo $p$, dẫn tới giả thuyết của Chương 12. Cremona biến phép xuống thang, độ cao và ký hiệu modula thành các thuật toán và lập bảng mọi đường cong có chuẩn dẫn nhỏ [@cremona1997].

## Đi tiếp từ đây

Chương 6 đếm điểm trên các trường hữu hạn, như @sec:tdsc-examples đã làm tại $p = 7$ và $p = 11$, và chứng minh cận Hasse. Chương 11 quay lại các đường cong $E_n$ với định lý Tunnell, định lý giải quyết $n = 17$. Chương 12 phát biểu giả thuyết Birch và Swinnerton-Dyer, giả thuyết dự đoán hạng và cấp của Ш. T16 định nghĩa nhóm Selmer và Ш bằng đối đồng điều Galois trên một trường số bất kỳ.

## Sách khác

[@silvermantate2015, Chapter 3] tính hạng bằng đẳng giống bậc 2 và giải chi tiết các đường cong $y^2 = x^3 + px$. [@silverman2009, Chapter X] trình bày phép xuống thang tổng quát, với nhóm Selmer và Ш, và cho các ảnh địa phương được dùng trong @sec:tdsc-local. [@cassels1991] trình bày phép xuống thang 2 đầy đủ và lý thuyết các phủ. [@cremona1997] mô tả các thuật toán ở dạng mà các chương trình hiện đại dùng.

Trong Mathlib [@mathlib2026], đa thức bậc ba có các nghiệm là các $e_i$ là `WeierstrassCurve.twoTorsionPolynomial`. Các thặng dư của @prop:tdsc-local-test dùng `ZMod` và `legendreSym`, và $\mathbb{Q}_p$ là `Padic`. Ánh xạ xuống thang, các phủ và nhóm Selmer chưa có trong Mathlib.

## Liên kết

T1, Chương 1 cho nâng nghiệm Hensel (@thm:zn-hensel), động cơ của các phép thử $p$-adic. T1, Chương 3 cho ký hiệu Legendre (@def:qres-legendre) và các bình phương modulo $2^k$ (@prop:qres-mod-2k). T1, Chương 9 chứng minh định lý Legendre về các conic (@thm:dio-legendre), nguyên lý Hasse vốn sai với các phủ của @sec:tdsc-selmer. N3, Chương 3 xây dựng các số $p$-adic (@def:cmpl-p-adic-numbers). Chương 4 của tập này chứng minh định lý Mordell (@thm:mord-mordell), được @thm:tdsc-rank-formula dùng đến, và công thức chỉ số (@prop:mord-index-formula) đứng sau @sec:tdsc-isogeny.
