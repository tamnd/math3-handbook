---
title: Ghi chú
source: content/N2-multivariable-calculus/03-curves/notes.md
source_hash: "aea14ded"
translator: agent
reviewed_by: ""
---

## Lịch sử

Độ dài của một đường cong là một trong những bài toán lâu đời nhất của giải tích. Archimedes kẹp chu vi của đường tròn giữa chu vi của các đa giác đều nội tiếp và ngoại tiếp nó, và với các 96-giác ông tìm được $3\tfrac{10}{71} < \pi < 3\tfrac{1}{7}$ [@heath1897]. Trong gần hai nghìn năm sau ông, không đường cong nào ngoài đường tròn và đường thẳng có độ dài đã biết. Nhiều nhà toán học cho rằng không đường cong đại số nào khác có thể được cầu trường, tức là có độ dài bằng độ dài của một đoạn thẳng mà ta dựng được.

Trường hợp đầu tiên xuất hiện năm 1657, khi William Neile cầu trường đường cong $y^2 = x^3$, vết của $(t^2, t^3)$ trong @exr:cur-lengths-practice. Năm 1658 Christopher Wren tìm ra rằng một nhịp của đường xicloit dài gấp 8 lần bán kính của bánh xe, như trong @ex:cur-cycloid-length. Christiaan Huygens nghiên cứu đường xicloit cho đồng hồ quả lắc của ông. Cuốn sách năm 1673 của ông định nghĩa tâm cong của một đường cong, tức là tâm của đường tròn mật tiếp của ta, và dùng đường cong mà các tâm này vạch ra [@huygens1673]. Sau đó Newton và Leibniz cho độ dài dưới dạng một tích phân, chính là @thm:arc-length-integral của ta, và Newton tính bán kính cong bằng phương pháp thông lượng.

Hệ khung của @def:frenet-frame và các phương trình của nó đến từ hai nhà toán học Pháp cùng một lúc. Jean Frédéric Frenet tìm ra các phương trình trong luận án năm 1847 của ông và công bố chúng năm 1852 [@frenet1852]. Joseph Alfred Serret tìm ra chúng một cách độc lập và công bố năm 1851 [@serret1851], nên chúng thường được gọi là các công thức Frenet-Serret. Định nghĩa độ dài bằng các đường gấp khúc nội tiếp, cho mọi đường cong liên tục, xuất hiện muộn hơn trong thế kỷ mười chín, cùng với các đường cong có độ dài vô hạn như trong @ex:cur-non-rectifiable. Định lý bốn đỉnh của @exr:cur-four-vertex có từ năm 1909 [@mukhopadhyaya1909].

## Đi tiếp từ đây

Chương 12 lấy tích phân các hàm và các trường vectơ dọc theo đường cong, với phần tử độ dài cung $ds = \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$ của chương này. Chương 14 làm cho mặt cong điều mà chương này làm cho đường cong. Nó đo diện tích bằng một tích phân của một tốc độ, nay là chuẩn của một tích có hướng, và vectơ pháp tuyến của nó đóng vai trò của $\mathbf{N}$. Độ cong và độ xoắn là điểm khởi đầu của hình học vi phân, trong đó độ cong của một mặt được đo bằng độ cong của các đường cong nằm trên nó.

## Sách khác

[@docarmo1976, Chapter 1] trình bày các đường cong phẳng và đường cong trong không gian, hệ khung Frenet, định lý cơ bản của @rem:cur-fundamental-theorem và định lý bốn đỉnh. [@rudin1976, Chapter 6] định nghĩa đường cong khả trường bằng các đường gấp khúc nội tiếp và chứng minh @thm:arc-length-integral. Mathlib có đạo hàm của một đường cong với giá trị trong một tích hoặc một không gian định chuẩn, `HasDerivAt`, và đo độ dài của một đường cong bằng biến phân của nó, `eVariationOn` [@mathlib2026].
