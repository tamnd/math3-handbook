---
title: "Tóm tắt"
source: content/N6-measure/10-differentiation/summary.md
source_hash: "632288ad"
translator: agent
reviewed_by: ""
---

- Một hàm là khả tích địa phương khi tích phân của nó trên mỗi tập compact là hữu hạn (@def:ldiff-locally-integrable). Các trung bình $A_r f(x)$ của nó trên các hình cầu liên tục theo $x$, và với $f$ liên tục chúng dần tới $f(x)$ tại mọi điểm (@prop:ldiff-continuous-averages).
- Từ hữu hạn hình cầu, phép chọn tham lam theo bán kính lấy ra các hình cầu rời nhau mà các hình cầu gấp ba của chúng phủ hợp, nên hợp có độ đo nhiều nhất là $3^n$ lần tổng độ đo của chúng (@thm:ldiff-vitali-lemma, @alg:ldiff-vitali). Với một họ vô hạn có bán kính bị chặn, một họ con rời nhau đếm được dùng được với hệ số $5$.
- Hàm cực đại $Mf(x)$ là trung bình lớn nhất của $|f|$ trên các hình cầu quanh $x$ (@def:ldiff-maximal). Nó nửa liên tục dưới, và nó không khả tích trừ khi $f = 0$ hầu khắp nơi (@prop:ldiff-maximal-not-integrable).
- Bất đẳng thức cực đại $m\{ Mf > \alpha \} \le \frac{3^n}{\alpha} \lVert f \rVert_1$ là bất đẳng thức kiểu yếu (@thm:ldiff-maximal-inequality). Với $p > 1$ nó cho $\lVert Mf \rVert_p \le C_p \lVert f \rVert_p$ (@prop:ldiff-maximal-lp). Với một dãy độ dài $N$, các tổng tiền tố cho hàm cực đại trong $O(N^2)$ bước (@alg:ldiff-maximal).
- Với $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, hầu hết mọi điểm là điểm Lebesgue, nên $A_r f(x) \to f(x)$ hầu khắp nơi (@thm:ldiff-lebesgue-differentiation, @def:ldiff-lebesgue-point). Chứng minh tách $f$ thành một phần liên tục và một phần nhỏ trong $L^1$, và kiểm soát phần thứ hai bằng bất đẳng thức cực đại.
- Hầu hết mọi điểm của một tập đo được là điểm mật độ, và hầu hết mọi điểm ở ngoài nó có mật độ $0$ (@def:ldiff-density-point, @thm:ldiff-density).
- Các trung bình cũng hội tụ tại các điểm Lebesgue trên các tập co lại đều, như các khoảng một phía và các khoảng nhị phân (@def:ldiff-shrink-nicely, @prop:ldiff-nicely). Vậy các tỉ số nhị phân của Chương 9 dần tới mật độ hầu khắp nơi. Các tích chập với hàm làm trơn cũng hội tụ tại các điểm Lebesgue (@prop:ldiff-approximate-identity).
- Tích phân của $f \in L^1[a, b]$ có đạo hàm $f$ hầu khắp nơi. Một hàm là tích phân của đạo hàm của nó khi và chỉ khi nó liên tục tuyệt đối (@def:ldiff-absolutely-continuous, @thm:ldiff-ftc). Hàm Cantor liên tục và tăng nhưng không liên tục tuyệt đối (@prop:ldiff-cantor). Một đạo hàm bị chặn, như đạo hàm của hàm Volterra, có $\int_a^b F' = F(b) - F(a)$ (@cor:ldiff-bounded-derivative).
- Với một độ đo $\nu = g \cdot m + \lambda$ trên $\mathbb{R}$ với $\lambda \perp m$, các tỉ số $\nu(E_k) / m(E_k)$ dần tới $g$ hầu khắp nơi, và $\lambda$ không thêm gì (@prop:ldiff-measure-derivative). Vậy một hàm tăng khả vi hầu khắp nơi với $\int_a^b F' \le F(b) - F(a)$, và một hàm có biến phân bị chặn cũng khả vi hầu khắp nơi (@thm:ldiff-monotone).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L^1_{\mathrm{loc}}(\mathbb{R}^n)$ | không gian các hàm khả tích địa phương trên $\mathbb{R}^n$ | @sec:ldiff-averages |
| $A_r f$ | trung bình của $f$ trên hình cầu $B(x, r)$, như một hàm của $x$ | @sec:ldiff-averages |
| $Mf$ | hàm cực đại Hardy-Littlewood của $f$ | @sec:ldiff-maximal |
