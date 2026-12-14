---
title: Tóm tắt
source: content/A1-linear-algebra/01-vectors/summary.md
source_hash: "577b231a"
translator: agent
reviewed_by: ""
---

- Một vectơ trong $\mathbb{R}^n$ là một danh sách $n$ số thực. Trong $\mathbb{R}^2$ và $\mathbb{R}^3$, nó cũng là một mũi tên, và hai cách nhìn cho cùng các tổng và bội.
- Vectơ được cộng và nhân với số theo từng thành phần. Tổng của hai mũi tên là đường chéo của hình bình hành dựng trên chúng, và tám quy tắc của @prop:vector-arithmetic suy ra từ các quy tắc của số.
- Tổ hợp tuyến tính là một tổng các bội của các vectơ. Bao tuyến tính của một vectơ là một đường thẳng, bao tuyến tính của hai vectơ là một mặt phẳng hoặc một đường thẳng, và ba vectơ trong $\mathbb{R}^3$ sinh ra toàn bộ không gian hoặc ít hơn.
- Robot ở phần mở đầu đến được $(8, 9)$ bằng 3 bước $\mathbf{u}$ và 2 bước $\mathbf{v}$, và đến được mọi điểm của mặt phẳng bằng các phần của bước.
- Tích vô hướng $\mathbf{u} \cdot \mathbf{v} = u_1 v_1 + \dots + u_n v_n$ cho độ dài $\lVert \mathbf{v} \rVert = \sqrt{\mathbf{v} \cdot \mathbf{v}}$, cho góc qua $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$, và cho phép thử $\mathbf{u} \cdot \mathbf{v} = 0$ để nhận ra góc vuông.
- Bất đẳng thức Cauchy-Schwarz $|\mathbf{u} \cdot \mathbf{v}| \leq \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$ đúng trong mọi $\mathbb{R}^n$, với đẳng thức xảy ra khi và chỉ khi một vectơ là bội của vectơ kia. Nó suy ra bất đẳng thức tam giác, và nó cho phép lấy công thức góc làm định nghĩa trong $\mathbb{R}^n$.
- Đường thẳng có dạng $\mathbf{p} + t\mathbf{d}$. Mặt phẳng trong $\mathbb{R}^3$ có dạng $\mathbf{n} \cdot \mathbf{x} = \mathbf{n} \cdot \mathbf{p}$, được xác định bởi một điểm và một vectơ pháp tuyến, và khoảng cách từ một điểm đến mặt phẳng là một cái bóng trên pháp tuyến.
- Tích có hướng $\mathbf{u} \times \mathbf{v}$ trong $\mathbb{R}^3$ trực giao với $\mathbf{u}$ và $\mathbf{v}$, và độ dài của nó là diện tích hình bình hành dựng trên chúng. Tích hỗn tạp $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})$ là một thể tích có dấu.
- Mọi thứ trừ tích có hướng đều đúng trong $\mathbb{R}^n$ với mọi $n$, nơi các chứng minh thay cho hình vẽ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{v}$ | một vectơ, viết bằng chữ in đậm | @sec:arrows-and-lists |
| $\mathbb{R}^n$ | các vectơ có $n$ thành phần thực | @sec:arrows-and-lists |
| $\mathbf{0}$ | vectơ không | @sec:sums-and-multiples |
| $\operatorname{span}(\mathbf{v}_1, \dots, \mathbf{v}_k)$ | bao tuyến tính của một danh sách vectơ | @sec:linear-combinations |
| $\mathbf{e}_i$ | vectơ đơn vị chính tắc có thành phần 1 ở vị trí $i$ | @sec:linear-combinations |
| $\mathbf{u} \cdot \mathbf{v}$ | tích vô hướng | @sec:dot-length-angle |
| $\lVert \mathbf{v} \rVert$ | độ dài của một vectơ | @sec:dot-length-angle |
| $\mathbf{u} \times \mathbf{v}$ | tích có hướng trong $\mathbb{R}^3$ | @sec:cross-product |
