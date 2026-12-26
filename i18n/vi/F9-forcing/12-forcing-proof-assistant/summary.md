---
title: "Tóm tắt"
source: content/F9-forcing/12-forcing-proof-assistant/summary.md
source_hash: "cf103a44"
translator: agent
reviewed_by: ""
---

- Một trợ lý chứng minh biết các kiểu và các hạng thức. Để có tính độc lập của CH, ta phải định nghĩa các công thức, các phép suy dẫn và lý thuyết ZFC như dữ liệu, và dựng các mô hình từ các kiểu.
- Một tập có thể là một cây với một kiểu chỉ số, và hai cây có thể bằng nhau như các tập hợp (@def:fpax-pset). Một vũ trụ đóng vai trò của một bản số không đạt tới được.
- “Độc lập” nói rằng không có phép suy dẫn nào của $\varphi$ và cũng không có phép suy dẫn nào của $\neg \varphi$ (@def:fpax-independence-statement).
- Trong một mô hình giá trị Boole, mỗi công thức có một giá trị trong $\mathbb{B}$ (@def:fpax-boolean-valued-model). Các luật của đẳng thức đúng (@prop:fpax-bvm-equality), và với một đại số hữu hạn, ta có thể tính các giá trị (@alg:fpax-values). Điều kiện $p$ cưỡng bức $\varphi$ khi và chỉ khi $e(p)$ không vượt quá giá trị đó (@prop:fpax-forcing-values).
- Các phép suy dẫn giữ các cận dưới của các giá trị (@thm:fpax-boolean-soundness), và mỗi tiên đề của ZFC có giá trị $1$ (@thm:fpax-bvm-zfc). Vậy một giá trị khác $1$ chỉ ra rằng ZFC không chứng minh được câu đang xét, nếu ZFC phi mâu thuẫn (@cor:fpax-independence).
- Một đại số có ccc giữ mọi bản số với giá trị $1$ (@prop:fpax-cardinals). Đại số các tập mở chính quy của $2^{\omega_2 \times \omega}$ cho CH giá trị $0$ (@thm:fpax-cohen).
- Chứng minh trong Lean 3 dùng các giá trị Boole. Chứng minh trong Isabelle/ZF dùng các mô hình bắc cầu đếm được và 22 thể hiện của tiên đề thay thế.
- Vào ngày 25 tháng 12 năm 2026, chúng tôi không tìm thấy chứng minh nào bằng máy của GCH trong $\mathbf{L}$, của định lý Easton, của một mô hình của tiên đề Martin, hay của định lý Scott.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{U}$ | một vũ trụ các kiểu | @sec:fpax-sets |
| $(x_i)_{i : \alpha}$ | cây với kiểu chỉ số $\alpha$ và các nhánh $x_i$ | @sec:fpax-sets |
| $\Gamma \vdash \varphi$ | có một phép suy dẫn của $\varphi$ từ $\Gamma$ | @sec:fpax-syntax |
| $x \Rightarrow y$ | phần tử $\neg x \vee y$ của một đại số Boole | @sec:fpax-boolean |
| $\mathbf{V}^{\mathbb{B}}$ | lớp mọi $\mathbb{B}$-tên | @sec:fpax-boolean |
| $\lVert \varphi \rVert$ | giá trị của $\varphi$ trong mô hình giá trị Boole | @sec:fpax-boolean |
| $\sigma^e$ | $\mathbb{B}$-tên của một $\mathbb{P}$-tên $\sigma$ | @sec:fpax-boolean |
| $\check{x}$ | $\mathbb{B}$-tên của tập $x$ | @sec:fpax-bvm-zfc |
| $U_{\alpha, n}$ | tập các bảng có số $1$ ở hàng $\alpha$ và cột $n$ | @sec:fpax-cohen |
