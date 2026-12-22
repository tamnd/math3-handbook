---
title: Tóm tắt
source: content/F3-set-theory/01-paradoxes-axioms/summary.md
source_hash: "e3bd68d6"
translator: agent
reviewed_by: ""
---

- Quy tắc tạo tập ngây thơ, “mỗi tính chất xác định một tập”, là sai. Tập $\{x : x \notin x\}$ của Russell cho một mâu thuẫn, và nghịch lý Cantor về tập của mọi tập là cùng một lập luận. Các tiên đề chỉ cho phép $\{x \in A : \varphi(x)\}$ bên trong một tập $A$ có tồn tại.
- Ngôn ngữ của lý thuyết tập hợp chỉ có $\in$ và $=$ (@def:zfc-formula). Một lớp là một công thức với một biến tự do (@def:zfc-class). Một lớp mà không tập nào có cùng các phần tử là một lớp thực sự, như $\mathbf{V}$ hay lớp Russell.
- Tiên đề ngoại diên và tiên đề tách cho tập rỗng duy nhất (@prop:zfc-empty-unique), $A \cap B$, $A \setminus B$ và $\bigcap \mathcal{F}$ với $\mathcal{F}$ khác rỗng (@prop:zfc-intersection-set). Không tập nào chứa mọi tập (@thm:zfc-no-universal-set).
- Tiên đề cặp, tiên đề hợp và tiên đề tập lũy thừa cho $\{a, b\}$, $\bigcup A$, $A \cup B$ và $\mathcal{P}(A)$. Tiên đề vô hạn cho một tập quy nạp (@def:zfc-inductive), và do đó $\omega$.
- Tiên đề thay thế nói rằng ảnh của một tập qua một hàm lớp là một tập (@def:zfc-replacement). Cùng với $\emptyset$ nó chứng minh tiên đề tách, và cùng với tiên đề tập lũy thừa nó chứng minh tiên đề cặp (@prop:zfc-replacement-separation, @prop:zfc-pairing-from-replacement).
- Tiên đề chính quy nói rằng mỗi tập khác rỗng có một phần tử $\in$-tối tiểu (@def:zfc-foundation). Vậy không tập nào là phần tử của chính nó, và không có vòng $a \in b \in a$ nào (@thm:zfc-no-self-member). Tiên đề chọn cho một hàm chọn với mỗi tập gồm các tập khác rỗng (@def:zfc-choice). ZF và ZFC là các danh sách của @def:zfc-zfc.
- Các tập hữu hạn di truyền là các tập trong các tầng $H_0 = \emptyset$, $H_{n+1} = \mathcal{P}(H_n)$ (@def:zfc-hereditarily-finite). Ánh xạ $d$ của Ackermann, với $d(n) = \{d(i) : \text{bit } i \text{ of } n \text{ is } 1\}$, là một song ánh từ $\mathbb{N}$ lên $\mathrm{HF}$ (@thm:zfc-ackermann), và @alg:zfc-ackermann và @alg:zfc-hf-ops tính toán với các mã. Mỗi tiên đề trừ tiên đề vô hạn đều đúng trong $\mathrm{HF}$ (@thm:zfc-hf-model).
- Trong Mathlib kiểu `ZFSet` thỏa các tiên đề như các định lý: `ZFSet.ext`, `ZFSet.mem_pair`, `ZFSet.mem_sUnion`, `ZFSet.mem_powerset`, `ZFSet.mem_sep`, `ZFSet.omega_succ` và `ZFSet.regularity`.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{V}$ | lớp của mọi tập | @sec:zfc-language |
| $\{x \in A : \varphi(x)\}$ | tập các phần tử của $A$ thỏa $\varphi$ | @sec:zfc-separation |
| $\bigcap \mathcal{F}$ | giao của một tập khác rỗng các tập | @sec:zfc-separation |
| $\bigcup A$ | hợp của các phần tử của $A$ | @sec:zfc-pairing-union |
| $\mathcal{P}(A)$ | tập lũy thừa của $A$ | @sec:zfc-pairing-union |
| $S(x)$ | số kế tiếp $x \cup \{x\}$ | @sec:zfc-infinity-replacement |
| $\omega$ | tập quy nạp nhỏ nhất | @sec:zfc-infinity-replacement |
| $F[A]$ | ảnh của tập $A$ qua hàm lớp $F$ | @sec:zfc-infinity-replacement |
| $H_n$ | tầng thứ $n$ của các tập hữu hạn di truyền | @sec:zfc-hereditarily-finite |
| $\mathrm{HF}$ | lớp các tập hữu hạn di truyền | @sec:zfc-hereditarily-finite |
| $d(n)$ | tập có mã Ackermann $n$ | @sec:zfc-hereditarily-finite |
| $c(x)$ | mã Ackermann của một tập hữu hạn di truyền | @sec:zfc-hereditarily-finite |
