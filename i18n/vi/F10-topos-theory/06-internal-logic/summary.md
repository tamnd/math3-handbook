---
title: "Tóm tắt"
source: content/F10-topos-theory/06-internal-logic/summary.md
source_hash: "9146f2f6"
translator: agent
reviewed_by: ""
---

- Một công thức trong ngữ cảnh $\vec{x}$ có nghĩa là một vật con của $[\![ \vec{x} ]\!]$. Các phép nối là các phép toán Heyting của $\operatorname{Sub}$, còn $\exists$ và $\forall$ là các liên hợp $\exists_\pi \dashv \pi^{-1} \dashv \forall_\pi$ (@def:intl-interpretation). Phép thế là ảnh ngược (@prop:intl-substitution).
- Chân lý tại một giai đoạn $a \colon U \to X$ là địa phương: nó truyền theo các mũi tên và dán được theo các toàn cấu (@prop:intl-local). Các mục của Kripke và Joyal tính nó, với các phủ cho “hoặc” và “có” (@thm:intl-kripke-joyal). Trên một site, các phủ là các sàng phủ, còn với các tiền bó thì chỉ là các sàng cực đại (@cor:intl-site-forcing).
- Các dãy suy diễn trong ngữ cảnh được suy dẫn bằng các quy tắc trực giác có ghi lại các biến, nên một kiểu có thể rỗng (@def:intl-deduction). Các quy tắc là đúng đắn trong mọi topos (@thm:intl-soundness).
- Một topos là topos Boole khi và chỉ khi $\forall p \colon \Omega \, (p \vee \neg p)$ là hằng đúng (@prop:intl-excluded-middle). Luật bài trung cho các câu thì yếu hơn.
- Tiên đề tách và tính ngoại diên đúng (@prop:intl-comprehension). Một quan hệ toàn phần và đơn trị là đồ thị của một mũi tên (@thm:intl-unique-choice), và các đơn cấu, toàn cấu và đẳng cấu có các công thức như trong lý thuyết tập hợp (@prop:intl-mono-epi).
- Vật các số thực Dedekind dùng các lát cắt hai phía (@def:intl-dedekind-reals). Nó là tiền bó hằng $\Delta \mathbb{R}$ với các tiền bó, và là bó các hàm thực liên tục trên một không gian (@thm:intl-dedekind-reals).
- Trong một topos Grothendieck, các luật của số hữu tỉ chỉ dùng $\wedge$, $\vee$, $\exists$ và các phương trình đều đúng cho $Q$ (@lem:intl-rationals). Thứ tự của $R_D$ có tính bắc cầu, và một số thứ ba có thể so sánh được với hai số khác (@lem:intl-real-order, @lem:intl-cotransitive).
- Trong $\mathsf{Sh}(\mathbb{R}^2)$, một đa thức bậc ba có hệ số biến thiên không có nghiệm nào biến thiên liên tục, nên định lý giá trị trung gian không đúng (@prop:intl-ivt). Dạng xấp xỉ có một chứng minh trực giác và đúng trong mọi topos Grothendieck (@prop:intl-approximate-ivt).
- Trong $\mathsf{Sh}(\mathbb{R})$, tiên đề trường cho $R_D$ đúng ở dạng $\neg \mathrm{inv}(x) \Rightarrow x = 0$, và không đúng ở dạng có “hoặc” và ở dạng có $\neg (x = 0)$.
- Tiên đề chọn ngoại tại cho tiên đề chọn nội tại, và tiên đề chọn nội tại làm cho một topos là topos Boole (@thm:intl-diaconescu, @cor:intl-internal-choice). Các $G$-tập tạo thành một topos Boole không có tiên đề chọn ngoại tại, và tiên đề chọn đếm được không đúng trong $\mathsf{Sh}(\mathbb{R})$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\vec{x} . \phi$ | một công thức $\phi$ trong ngữ cảnh $\vec{x}$ | @sec:intl-language |
| $[\![ \vec{x} . \phi ]\!]$ | vật con của $[\![ \vec{x} ]\!]$ là nghĩa của công thức | @sec:intl-language |
| $\forall_f$ | liên hợp phải của $f^{-1}$ trên các vật con | @sec:intl-language |
| $U \Vdash \phi(a)$ | giai đoạn $a \colon U \to X$ cưỡng bức $\phi$ | @sec:intl-kripke-joyal |
| $\phi \vdash_{\vec{x}} \psi$ | một dãy suy diễn trong ngữ cảnh $\vec{x}$ | @sec:intl-sequents |
| $\exists ! y \, \phi$ | có đúng một $y$ với $\phi$ | @sec:intl-comprehension |
| $Q$ | vật các số hữu tỉ của một topos có vật số tự nhiên | @sec:intl-reals |
| $R_D$ | vật các số thực Dedekind | @sec:intl-reals |
| $\iota q$ | số thực của số hữu tỉ $q$ | @sec:intl-analysis |
| $x \approx_\delta x'$ | $x$ và $x'$ nằm trong cùng một khoảng hữu tỉ có độ dài nhỏ hơn $\delta$ | @sec:intl-analysis |
| $[\phi]$ | tập mở lớn nhất trên đó $\phi$ đúng, trong $\mathsf{Sh}(X)$ | @sec:intl-reals |
