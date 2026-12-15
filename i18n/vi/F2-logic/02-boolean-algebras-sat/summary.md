---
title: Tóm tắt
source: content/F2-logic/02-boolean-algebras-sat/summary.md
source_hash: "b7be4aab"
translator: agent
reviewed_by: ""
---

- Một literal là một biến hoặc phủ định của nó, và một mệnh đề tuyển là một phép tuyển các literal (@def:bool-literal). Một CNF là một phép hội các mệnh đề tuyển (@def:bool-cnf), và một DNF là một phép tuyển các phép hội literal (@def:bool-dnf).
- Mỗi công thức tương đương với một DNF và với một CNF (@thm:bool-normal-form): đọc chúng từ bảng, hoặc viết lại bằng các luật logic (@alg:bool-cnf). Một số công thức cần một CNF có kích thước mũ (@prop:bool-cnf-blowup).
- Mỗi hàm Boole là hàm của một công thức theo $\neg$, $\wedge$, $\vee$ (@thm:bool-functional-completeness), nên $\{\neg, \wedge\}$, $\{\to, \bot\}$ và $\{\uparrow\}$ là đầy đủ hàm. $\{\wedge, \vee, \to\}$ thì không, vì các công thức của nó đúng khi mọi biến đúng (@prop:bool-monotone-incomplete).
- Một đại số Boole có phép hợp, phép giao, phần bù, 0 và 1 với các tiên đề của @def:bool-algebra. Ví dụ: $\mathcal{P}(X)$, $\mathbf{2}$, các tập con hữu hạn và đối hữu hạn của $\mathbb{N}$, và đại số Lindenbaum $\mathcal{L}_V$ của các công thức sai khác một phép tương đương (@prop:bool-lindenbaum). Các luật của @prop:bool-laws suy ra từ các tiên đề, và $a \leq b$ khi $a \wedge b = a$; trong $\mathcal{L}_V$ thứ tự này là $\models$. Một đại số Boole là một vành với $aa = a$ (@prop:bool-ring).
- Một nguyên tử là một phần tử khác không cực tiểu (@def:bool-atom). Một đại số Boole hữu hạn đẳng cấu với tập lũy thừa của tập các nguyên tử của nó (@thm:bool-finite-representation), nên nó có $2^n$ phần tử. Với $\mathcal{L}_V$ có $n$ biến, điều này lại cho $2^{2^n}$ lớp và DNF.
- Một lọc là một tập đóng với phép giao và đóng theo chiều đi lên, chứa 1 (@def:bool-filter), và một siêu lọc là một lọc thực sự tối đại (@def:bool-ultrafilter). Một lọc thực sự là siêu lọc khi và chỉ khi nó chứa $a$ hoặc $a'$ với mỗi $a$ (@prop:bool-ultrafilter-char). Siêu lọc ứng với các đồng cấu vào $\mathbf{2}$, và với $\mathcal{L}_V$ chúng ứng với các phép gán chân trị.
- Trong một đại số Boole đếm được, mỗi lọc thực sự nằm trong một siêu lọc (@lem:bool-ultrafilter-exists), và bổ đề Zorn bỏ được điều kiện này. Định lý Stone: mỗi đại số Boole đẳng cấu với một đại số tập hợp, qua $a \mapsto \{U : a \in U\}$ (@thm:bool-stone).
- SAT hỏi một tập hữu hạn các mệnh đề tuyển có thỏa được không (@def:bool-sat). Với các công thức Horn, thuật toán đánh dấu quyết định điều này trong thời gian tuyến tính (@thm:bool-horn-sat). Phép biến đổi Tseitin biến mỗi công thức thành một CNF có kích thước tuyến tính, thỏa được khi và chỉ khi công thức thỏa được (@prop:bool-tseitin). Định lý Cook nói rằng mọi bài toán trong NP quy về SAT.
- DPLL dùng lan truyền đơn vị, literal thuần và phép tách nhánh (@alg:bool-dpll), và nó đúng (@prop:bool-dpll-correct). Trên các công thức chuồng bồ câu $P_n$ nó cần thời gian mũ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p \uparrow q$ | phép nối NAND, có giá trị 0 chỉ khi cả hai vế có giá trị 1 | @sec:bool-complete-sets |
| $a'$ | phần bù của một phần tử của một đại số Boole | @sec:bool-algebras |
| $a \oplus b$ | phép cộng của một vành Boole, $(a \wedge b') \vee (a' \wedge b)$ | @sec:bool-algebras |
| $\mathbf{2}$ | đại số Boole có hai phần tử 0 và 1 | @sec:bool-algebras |
| $\mathcal{L}_{V}$ | đại số Lindenbaum của các công thức theo một tập biến, sai khác tương đương logic | @sec:bool-algebras |
| $\operatorname{At}(B)$ | tập các nguyên tử của một đại số Boole | @sec:bool-atoms |
| $\operatorname{Ult}(B)$ | tập các siêu lọc của một đại số Boole | @sec:bool-ultrafilters |
