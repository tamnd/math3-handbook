---
title: "Bài tập"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/exercises.md
source_hash: "3184ae1a"
translator: agent
reviewed_by: ""
---

::: exercise exr:qmcd-radical-13 {level=1}
Tính $\varphi_2(13)$ và $\varphi_3(13)$. Sau đó tìm chỉ số $i < 16$ có $\varphi_2(i) = 5/16$.
:::

::: exercise exr:qmcd-equal-spacing {level=1}
Cho $0 \le c < 1/n$, và cho $x_i = c + i/n$ với $i = 0, \dots, n - 1$. Chỉ ra rằng $D^*_n = \frac{1}{2n} + \lvert c - \frac{1}{2n} \rvert$. Giá trị $c$ nào cho giá trị nhỏ nhất?
:::

::: exercise exr:qmcd-koksma-exp {level=1}
Lấy 16 điểm đầu tiên của dãy van der Corput cơ số 2 và $f(x) = e^x$. Tìm $D^*_{16}$, cận của @thm:qmcd-koksma, và sai số thật $Q_{16}(f) - (e - 1)$ với sáu chữ số. Cận lớn hơn sai số thật bao nhiêu lần?
:::

::: exercise exr:qmcd-fibonacci-13 {level=1}
Lấy quy tắc dàn với $n = 13$ và $z = (1, 8)$. Liệt kê các điểm dưới dạng các cặp số nguyên $(k, 8k \bmod 13)$. Tìm một $h \in L^\perp$ khác không có tích $\max(1, \lvert h_1 \rvert) \max(1, \lvert h_2 \rvert)$ nhỏ nhất. Tính $e_{13}^2(z)$ từ (1) của @sec:qmcd-lattice với $\alpha = 1$ và $\gamma_1 = \gamma_2 = 1$.
:::

::: exercise exr:qmcd-lower-half {level=2}
Chỉ ra rằng mọi danh sách gồm $n$ điểm trong $[0, 1)^d$ có $D^*_n \ge 1/(2n)$. Dùng các hộp $[0, a)$ với $a = (t, 1, \dots, 1)$ và @prop:qmcd-one-dimension.
:::

::: exercise exr:qmcd-warnock-one-dim {level=2}
Cho $d = 1$ và cho $x_{(1)} \le \dots \le x_{(n)}$ là các điểm theo thứ tự tăng. Dùng @prop:qmcd-l2-formula để chỉ ra rằng

$$ D_2^2 = \frac{1}{12 n^2} + \frac{1}{n} \sum_{i=1}^n \Big( x_{(i)} - \frac{2i - 1}{2n} \Big)^2 . $$

Suy ra rằng các trung điểm $(2i - 1)/(2n)$ là tập tốt nhất duy nhất, với $D_2 = 1/(\sqrt{12} \, n)$.
:::

::: exercise exr:qmcd-hk-variation {level=2}
Chỉ ra rằng $V_{\mathrm{HK}}(f) = 3$ với $f(x) = x_1 x_2$ trên $[0, 1]^2$. Với một hàm $g$ không trơn, chia hình vuông thành $k \times k$ ô vuông bằng nhau, và lập tổng trên các ô vuông $[a_1, a_1 + \frac{1}{k}] \times [a_2, a_2 + \frac{1}{k}]$ của

$$ \Big\lvert g\big(a_1 + \tfrac{1}{k}, a_2 + \tfrac{1}{k}\big) - g\big(a_1 + \tfrac{1}{k}, a_2\big) - g\big(a_1, a_2 + \tfrac{1}{k}\big) + g(a_1, a_2) \Big\rvert . $$

Biến phân Vitali là cận trên đúng của những tổng như vậy theo mọi cách chia thành ô, và nó là một phần của $V_{\mathrm{HK}}$. Cho $g$ là hàm chỉ thị của $\{x_1 + x_2 \le 1\}$. Chỉ ra rằng tổng không nhỏ hơn $k$, nên $g$ có biến phân vô hạn.
:::

::: exercise exr:qmcd-vdc-sequence {level=2}
Chỉ ra rằng dãy van der Corput cơ số $b$ là một dãy $(0, 1)$ trong cơ số $b$. Dùng sự kiện rằng $m$ chữ số đầu của $\varphi_b(i)$ và $m$ chữ số của $i \bmod b^m$ xác định lẫn nhau.
:::

::: exercise exr:qmcd-dual-lattice {level=2}
Cho $L^\perp$ là dàn đối ngẫu của quy tắc dàn hạng 1 với $n$ điểm và vectơ sinh $z$. Chỉ ra rằng $L^\perp$ là một nhóm con của $\mathbb{Z}^d$ chứa $n \mathbb{Z}^d$. Chỉ ra rằng khi $\gcd(z_1, n) = 1$, $L^\perp$ có đúng $n^{d-1}$ điểm trong $\{0, \dots, n - 1\}^d$.
:::

::: exercise exr:qmcd-shift-structure {level=2}
Cho $P$ là một dàn hạng 1 và $\Delta \in [0, 1)^d$.

1. Chỉ ra rằng $P + \Delta$ là một lớp kề của nhóm $P$ trên xuyến $[0, 1)^d$.
2. Với giả thiết của @prop:qmcd-lattice-error, chỉ ra rằng sai số của quy tắc dịch là $\sum_{h \in L^\perp \setminus \{0\}} \hat{f}(h) e^{2 \pi i h \cdot \Delta}$.
3. Chỉ ra rằng một phép dịch có thể làm thay đổi độ lệch sao: so sánh $\{0, \frac{1}{2}\}$ với ảnh của nó qua phép dịch $\frac{1}{4}$.
:::

::: exercise exr:qmcd-cbc-1021 {level=2 compute=true}
Dùng hàm `CBC` của gói trong `examples/C13/qmc`, hoặc chương trình của riêng bạn, để chạy cách dựng với $n = 1021$, $d = 20$, $\alpha = 1$ và $\gamma_j = 1/j^2$. Báo cáo $z$, sai số xấu nhất $e_n(z)$ và cận của @thm:qmcd-cbc tại $\lambda = 1$. So sánh $e_n(z)$ với sai số của 100 vectơ ngẫu nhiên có $z_1 = 1$.
:::

::: exercise exr:qmcd-halton-one-dim {level=3}
Cho $d = 1$ và $b \ge 2$. Viết $n = \sum_k a_k b^k$ trong cơ số $b$, và đặt $s_b(n) = \sum_k a_k$. Chỉ ra rằng $n$ điểm đầu tiên của dãy van der Corput cơ số $b$ có $n D^*_n \le s_b(n)$. Chỉ ra rằng dấu bằng xảy ra khi $n = b^k$.
:::

::: exercise exr:qmcd-roth-two {level=3}
Cho $n = 2$. Tìm $m$, các số $E_r$ và cận (1) trong chứng minh của @thm:qmcd-roth. Dùng công thức Warnock để tính $D_2$ của tập $\{(\frac{1}{4}, \frac{3}{4}), (\frac{3}{4}, \frac{1}{4})\}$, và so sánh cả hai số với $c \sqrt{\log 2}/2$.
:::

::: exercise exr:qmcd-schmidt-sequence {level=3 source=schmidt1972b}
Cho $x_0, x_1, \dots$ là một dãy trong $[0, 1)$, và cho $D^*_n$ là độ lệch của $n$ điểm đầu tiên của dãy. Với $N \ge 2$, cho $P_N$ là $N$ điểm $(x_i, i/N)$, $i < N$, trong $[0, 1)^2$.

1. Chỉ ra rằng $N D^*_N(P_N) \le \max_{1 \le n \le N} n D^*_n + 1$.
2. Dùng định lý Schmidt của @sec:qmcd-lower để chỉ ra rằng $n D^*_n \ge c \log n - 1$ với vô hạn giá trị $n$.
:::

::: exercise exr:qmcd-lean-radical-inverse {level=2 lean=true}
Chứng minh trong Lean rằng nghịch đảo cơ số nằm trong $[0, 1)$ và là đơn ánh trên $\mathbb{N}$. Định nghĩa làm việc trên danh sách các chữ số, chữ số thấp nhất đứng đầu, theo đúng thứ tự mà `Nat.digits` cho.

```lean
/-- The value of a list of base `b` digits, lowest first, read after the point. -/
noncomputable def radInvList (b : ℕ) : List ℕ → ℝ
  | [] => 0
  | a :: l => ((a : ℝ) + radInvList b l) / b

/-- The radical inverse of `i` in base `b`. -/
noncomputable def radInv (b i : ℕ) : ℝ := radInvList b (Nat.digits b i)

example (b i : ℕ) (hb : 2 ≤ b) : radInv b i ∈ Set.Ico (0 : ℝ) 1 := by
  sorry

example (b : ℕ) (hb : 2 ≤ b) : Function.Injective (radInv b) := by
  sorry
```
:::

## Cùng trao đổi

- Hãy nói với một người bạn vì sao tập các tâm ô là một tập điểm tồi trong năm chiều, và vì sao các điểm Halton tốt hơn. Dùng @fig:qmcd-opening và bảng của @sec:qmcd-opening.
- Với các điểm Halton trong các cơ số 2 và 3 và $n = 1000$, cận của @thm:qmcd-halton-bound khoảng 24 lần giá trị thật của $n D^*_n$. Vì sao người ta vẫn dùng những cận như vậy? Chúng cho bạn biết điều gì, và không cho bạn biết điều gì?
- Một đồng nghiệp báo cáo một ước lượng tựa Monte Carlo với “sai số $10^{-6}$”. Bạn hỏi lại câu gì? Phương pháp nào của @sec:qmcd-randomized cho một câu trả lời trung thực?
- *Dạy lại cho người khác.* Vẽ @fig:qmcd-nets lên bảng. Chỉ ra rằng mỗi họ trong năm họ hộp có diện tích $1/16$ có một điểm trong mỗi hộp, rồi dịch các điểm theo một vectơ nhỏ và đếm lại.
- Dự án: Với hàm dưới dấu tích phân của kho ví dụ $g_d$ của @sec:qmcd-next, hãy chạy một dàn dựng từng thành phần và các điểm Halton, mỗi tập với mười phép dịch ngẫu nhiên, cho $d = 5, 20, 50$. Vẽ các sai số chuẩn theo $n$ và khớp các hệ số góc.
