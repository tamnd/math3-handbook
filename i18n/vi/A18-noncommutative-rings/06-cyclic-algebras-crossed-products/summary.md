---
title: "Tóm tắt"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/summary.md
source_hash: "a9276c3e"
translator: agent
reviewed_by: ""
---

- Với một nhóm hữu hạn $G$ các tự đẳng cấu của một trường $K$ có trường cố định $F = K^G$, định lý Artin cho $[K : F] = \lvert G \rvert$ (@thm:divr-artin). Chứng minh dùng bổ đề Dedekind (@prop:divr-independence) và không dùng lý thuyết Galois. Chuẩn và vết của $a \in K$ nằm trong $F$ (@eq:divr-norm).
- Một hệ nhân tử là một hàm $c : G \times G \to K^\times$ thỏa điều kiện đối chu trình @eq:divr-cocycle. Tích chéo $(K, G, c)$ có cơ sở $u_\sigma$ trên $K$, với $u_\sigma a = \sigma(a) u_\sigma$ và $u_\sigma u_\tau = c(\sigma, \tau) u_{\sigma\tau}$. Tích chéo có tính kết hợp khi và chỉ khi $c$ thỏa điều kiện đối chu trình (@lem:divr-associative), và phần tử $1$ của nó là $c(1, 1)^{-1} u_1$.
- $(K, G, c)$ là một đại số đơn tâm có số chiều $n^2$ trên $F$ với $C_A(K) = K$ (@thm:divr-crossed-product). Ngược lại, mỗi đại số đơn tâm có số chiều $n^2$ mà có một trường con $K$ như vậy đều là một tích chéo (@prop:divr-crossed-converse).
- Một phép đổi cơ sở nhân $c$ với một đối bờ (@eq:divr-coboundary). Với $c = 1$, ánh xạ $\Phi$ vào $\operatorname{End}_F(K)$ là một đẳng cấu, nên $(K, G, 1) \cong M_n(F)$ (@prop:divr-split). Các lớp hệ nhân tử tạo thành $H^2(G, K^\times)$, và nhóm này tương ứng với $\operatorname{Br}(K/F)$; ta phát biểu điều này mà không chứng minh.
- Với $G$ là nhóm cyclic có phần tử sinh $\sigma$, các tích chéo là các đại số cyclic $(K/F, \sigma, b)$ với $u^n = b \in F^\times$ (@def:divr-cyclic-algebra, @lem:divr-cyclic-crossed). Chúng thỏa $(c u)^n = N(c) \, b$ (@eq:divr-cu-power), và chỉ lớp của $b$ môđulô các chuẩn là quan trọng (@eq:divr-change-b).
- Tiêu chuẩn về chuẩn: $(K/F, \sigma, b) \cong M_n(F)$ khi và chỉ khi $b$ là một chuẩn. Nếu không $b^i$ nào với $0 < i < n$ là chuẩn, thì đại số này là một đại số chia. Với $n$ nguyên tố, đại số này là một đại số chia khi và chỉ khi $b$ không phải là chuẩn (@thm:divr-norm-criterion).
- Với trường bậc ba $K = \mathbb{Q}(\theta)$, trong đó $\theta^3 + \theta^2 - 2\theta - 1 = 0$ và $\sigma(\theta) = \theta^2 - 2$, giá trị $v_2$ của mọi chuẩn đều là bội của $3$. Vậy $(K/\mathbb{Q}, \sigma, 2)$ là một đại số chia có số chiều $9$ trên $\mathbb{Q}$ (@prop:divr-degree-three).
- Các chuỗi Laurent xoắn $K((t; \sigma))$ tạo thành một vành chia. Với $\sigma$ cấp $n$, vành chia này là một đại số cyclic bậc $n$ trên tâm $F((t^n))$ của nó. Với $\sigma$ cấp vô hạn, tâm của vành chia này là $F$, và vành chia này có số chiều vô hạn (@prop:divr-laurent).
- Trong đặc số $\neq 2$, các đại số cyclic bậc $2$ là các đại số quaternion, và mọi đại số chia tâm bậc $2$ đều là một đại số quaternion (@prop:divr-degree-two). Wedderburn đã chứng minh rằng mọi đại số chia tâm bậc $3$ đều là đại số cyclic (@thm:divr-wedderburn-cubic, chỉ phát biểu).
- Amitsur đã tìm ra các đại số chia không phải là tích chéo (@thm:divr-amitsur-noncrossed, chỉ phát biểu). Trên các trường số, mọi đại số chia tâm đều là đại số cyclic. Vào ngày 2026-12-30, chúng tôi chưa biết câu trả lời nào cho câu hỏi liệu mọi đại số chia bậc nguyên tố $p \geq 7$ có phải là đại số cyclic hay không.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $K^G$ | trường cố định của một nhóm $G$ các tự đẳng cấu của $K$ | @sec:divr-artin |
| $N(a)$, $\operatorname{Tr}(a)$ | chuẩn $\prod_{\sigma \in G} \sigma(a)$ và vết $\sum_{\sigma \in G} \sigma(a)$ của $a \in K$ | @sec:divr-artin |
| $c(\sigma, \tau)$ | một hệ nhân tử, một hàm $G \times G \to K^\times$ thỏa điều kiện đối chu trình | @sec:divr-crossed-product |
| $(K, G, c)$ | tích chéo của $K$ và $G$ với hệ nhân tử $c$ | @sec:divr-crossed-product |
| $u_\sigma$ | phần tử cơ sở của $(K, G, c)$ ứng với $\sigma \in G$ | @sec:divr-crossed-product |
| $H^2(G, K^\times)$ | nhóm các hệ nhân tử theo môđulô các đối bờ | @sec:divr-factor-sets |
| $\operatorname{Br}(K/F)$ | nhóm Brauer tương đối, tập các lớp trong $\operatorname{Br}(F)$ mà $K$ phân rã | @sec:divr-factor-sets |
| $(K/F, \sigma, b)$ | đại số cyclic với $u a = \sigma(a) u$ và $u^n = b$ | @sec:divr-cyclic |
| $v_2(x)$ | số mũ của $2$ trong một số hữu tỉ $x$ khác không | @sec:divr-degree-three |
| $K((t; \sigma))$ | các chuỗi Laurent xoắn với $t a = \sigma(a) t$ | @sec:divr-laurent |
| $\operatorname{ord}(f)$ | cấp của một chuỗi Laurent khác không, số $i$ nhỏ nhất với $a_i \neq 0$ | @sec:divr-laurent |
| $\operatorname{Nrd}(x)$ | chuẩn rút gọn của $x$ trong một đại số cyclic bậc $3$ | @exr:divr-reduced-norm |
