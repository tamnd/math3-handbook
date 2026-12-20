---
title: "Tóm tắt"
source: content/F5-computability/11-turing-degrees/summary.md
source_hash: "17501205"
translator: agent
reviewed_by: ""
---

- Các tập quy dẫn được về nhau tạo thành một bậc. Các bậc m được sắp thứ tự bộ phận, phép nối $A \oplus B$ cho cận trên nhỏ nhất, và $\deg_m(K)$ là bậc m c.e. lớn nhất (@def:tdeg-m-degree, @prop:tdeg-m-order).
- Một tập sáng tạo là một tập c.e. có phần bù sản sinh. $K$ và tập các định lý của một lý thuyết c.e. nhất quán chứa $\mathsf{Q}$ là sáng tạo (@def:tdeg-creative, @prop:tdeg-k-creative, @prop:tdeg-theory-creative).
- Myhill: các tập sáng tạo là đầy đủ $1$, và các tập tương đương $1$ thì đẳng cấu tính được, bằng phương pháp qua lại. Vậy mọi tập sáng tạo đều là một bản sao của $K$ (@thm:tdeg-myhill-creative, @thm:tdeg-myhill-isomorphism, @prop:tdeg-creative-iso).
- Tập đơn của Post là c.e., không quyết định được và không sáng tạo (@alg:tdeg-simple, @thm:tdeg-post-simple, @prop:tdeg-simple-not-creative).
- Các bậc Turing có một phần tử nhỏ nhất $\mathbf{0}$, các phép nối và một bước nhảy. Mỗi bậc là đếm được, và có không đếm được bậc (@def:tdeg-turing-degree, @prop:tdeg-uncountable).
- Kleene và Post: các mở rộng hữu hạn với lời sấm $\emptyset'$ dựng nên các bậc không so sánh được nằm dưới $\mathbf{0}'$ (@thm:tdeg-kleene-post, @alg:tdeg-kleene-post).
- Friedberg và Muchnik: một cách dựng ưu tiên với tổn thương hữu hạn dựng nên các bậc c.e. không so sánh được, và điều này trả lời bài toán Post (@thm:tdeg-friedberg-muchnik, @alg:tdeg-friedberg-muchnik, @prop:tdeg-finite-injury).
- Các bậc c.e. trù mật, mọi bậc c.e. nằm trên $\mathbf{0}$ đều tách được, và tồn tại các cặp cực tiểu (@thm:tdeg-sacks, @thm:tdeg-minimal-pair).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A \equiv_m B$ | $A \le_m B$ và $B \le_m A$, tương đương m | @sec:tdeg-m-degrees |
| $A \equiv_1 B$ | $A \le_1 B$ và $B \le_1 A$ | @sec:tdeg-m-degrees |
| $\deg_m(A)$ | bậc m của $A$ | @sec:tdeg-m-degrees |
| $A \oplus B$ | phép nối, $\{ 2x : x \in A \} \cup \{ 2x + 1 : x \in B \}$ | @sec:tdeg-m-degrees |
| $\mathrm{Thm}_T$ | mã của các định lý của $T$ | @sec:tdeg-creative |
| $W_{e, s}$ | các $x < s$ mà trên đó $P_e$ dừng trong vòng $s$ bước | @sec:tdeg-simple |
| $\deg(A)$ | bậc Turing của $A$ | @sec:tdeg-degrees |
| $\mathbf{0}$, $\mathbf{0}'$ | các bậc của $\emptyset$ và của $\emptyset'$ | @sec:tdeg-degrees |
| $\mathbf{a} \vee \mathbf{b}$ | phép nối của hai bậc | @sec:tdeg-degrees |
| $\varphi^\tau_e$ | hàm bộ phận của chương trình có lời sấm $e$ với các câu trả lời của xâu $\tau$ | @sec:tdeg-degrees |
| $\varphi^Y_e(x)[s]$ | lần chạy của chương trình có lời sấm $e$ trên $x$ với lời sấm $Y$ trong nhiều nhất $s$ bước | @sec:tdeg-friedberg-muchnik |
