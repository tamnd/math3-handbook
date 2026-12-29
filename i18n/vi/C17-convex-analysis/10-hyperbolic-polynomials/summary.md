---
title: "Tóm tắt"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/summary.md
source_hash: "6ed7663d"
translator: agent
reviewed_by: ""
---

- Một đa thức thuần nhất $p$ bậc $m$ trên $\mathbb{R}^n$ hyperbolic theo hướng $e$ nếu $p(e) > 0$ và $t \mapsto p(x - t e)$ chỉ có nghiệm thực với mỗi $x$ (@def:hpbl-hyperbolic). Các nghiệm này là các trị riêng $\lambda_1(x) \ge \dots \ge \lambda_m(x)$, và $p(x - t e) = p(e) \prod_j (\lambda_j(x) - t)$.
- Tích của các dạng tuyến tính dương tại $e$, dạng Lorentz theo hướng $(0, 1)$ và $\det$ trên $\mathbb{S}^d$ theo hướng $I$ là các đa thức hyperbolic. Đa thức $\det(\sum_j x_j A_j)$ với $A_j \in \mathbb{S}^d$ cũng vậy, theo một hướng $e$ với $\sum_j e_j A_j \succ 0$ (@lem:hpbl-determinantal).
- Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. Khi đó $D_e p$ hyperbolic theo hướng $e$, và với $m \ge 2$ các trị riêng của nó xen kẽ với các trị riêng của $p$ (@prop:hpbl-derivative). Vậy mọi $e_k$ đều hyperbolic theo hướng $\mathbf{1}$.
- Định lý Gårding (@thm:hpbl-garding). Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. Khi đó $\Lambda_{++}(p, e)$ là thành phần liên thông của $\{ p \ne 0 \}$ chứa $e$. Với mỗi $a \in \Lambda_{++}$, $p$ hyperbolic theo hướng $a$ với cùng các nón. $\Lambda_+$ và $\Lambda_{++}$ là các nón lồi, $\Lambda_+$ là bao đóng của $\Lambda_{++}$, $\lambda_m$ lõm và $\lambda_1$ lồi.
- Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. Khi đó $p^{1/m}$ lõm trên $\Lambda_+$ (@thm:hpbl-root-concave), và mỗi tổng $\sigma_k$ của $k$ trị riêng lớn nhất là hàm lồi (@prop:hpbl-sum-largest). Nếu $f : \mathbb{R}^m \to (-\infty, +\infty]$ lồi và đối xứng, thì $f \circ \lambda$ lồi (@thm:hpbl-spectral-functions).
- Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. Các nón đạo hàm $\Lambda_+(p^{(k)}, e)$ của nó lớn dần theo $k$, và $\Lambda_+(p^{(m-1)}, e)$ là một nửa không gian đóng (@prop:hpbl-nested). Mọi mặt của $\Lambda_+(p, e)$ đều là mặt lộ (@thm:hpbl-exposed).
- Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. Khi đó $-\log p$ là một hàm chắn tự tương hợp trên $\Lambda_{++}$ với $\varphi(t x) = \varphi(x) - m \log t$. Nó tiến tới $+\infty$ tại biên, và ma trận Hesse của nó xác định dương khi và chỉ khi $\Lambda_+$ không chứa đường thẳng nào (@thm:hpbl-barrier).
- Một quy hoạch hyperbolic cực tiểu hóa $\langle c, x \rangle$ với ràng buộc $A x = b$ và $x \in \Lambda_+(p, e)$ (@def:hpbl-program). Các quy hoạch tuyến tính, quy hoạch nón bậc hai và quy hoạch nửa xác định đều là quy hoạch hyperbolic.
- Helton và Vinnikov (@thm:hpbl-helton-vinnikov). Một đa thức $p$ trên $\mathbb{R}^3$ hyperbolic bậc $d$ theo hướng $(1, 0, 0)$ với $p(1, 0, 0) = 1$ khi và chỉ khi $p = \det(x I + y B + z C)$ với $B, C \in \mathbb{S}^d$ nào đó.
- Với $n \ge 2$, $e_{n-1}(x) = \det(\operatorname{diag}(x_1, \dots, x_{n-1}) + x_n J)$, nên nón của nó là nón phổ diện (@prop:hpbl-elementary-determinant). Cả $x_3^4 - x_1^4 - x_2^4$ và đa thức đối của nó đều không hyperbolic theo bất kỳ hướng nào (@ex:hpbl-quartic).
- Brändén tìm ra một đa thức chỉ có không điểm thực $f$ theo 8 biến với $f(0) = 1$, dựng từ khối lập phương Vámos, sao cho không có lũy thừa $f^N$ nào bằng $\det(I + \sum_i x_i A_i)$ với các ma trận Hermite $A_i$ (@thm:hpbl-branden). Giả thuyết Lax tổng quát nói rằng mọi nón hyperbolic đều là nón phổ diện. Trong các nguồn của chương này, giả thuyết đó còn mở.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\lambda_j(x)$ | trị riêng lớn thứ $j$ của $x$ với $p$ và $e$ | @sec:hpbl-definition |
| $\lambda(x)$ | vectơ $(\lambda_1(x), \dots, \lambda_m(x))$ | @sec:hpbl-definition |
| $E_j$, $e_k$ | các đa thức đối xứng sơ cấp | @sec:hpbl-definition |
| $\Lambda_+(p, e)$ | nón hyperbolic, $\lambda_m \ge 0$ | @sec:hpbl-garding |
| $\Lambda_{++}(p, e)$ | phần trong của nó, $\lambda_m > 0$ | @sec:hpbl-garding |
| $\sigma_k(x)$ | tổng của $k$ trị riêng lớn nhất | @sec:hpbl-concave |
| $u \prec v$ | $u$ bị trội bởi $v$ | @sec:hpbl-concave |
| $p^{(k)}$ | đạo hàm $D_e^k p$ | @sec:hpbl-relaxations |
| $\operatorname{mult}_p(x)$ | số trị riêng bằng không của $x$ | @sec:hpbl-relaxations |
| $\varphi$ | hàm chắn $-\log p$ trên $\Lambda_{++}$ | @sec:hpbl-barrier |
