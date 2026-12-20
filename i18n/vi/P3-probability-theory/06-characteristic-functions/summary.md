---
title: Tóm tắt
source: content/P3-probability-theory/06-characteristic-functions/summary.md
source_hash: "fe99ce85"
translator: agent
reviewed_by: ""
---

- Hàm đặc trưng $\varphi_X(t) = \mathbb{E}[e^{itX}]$ tồn tại với mọi phân phối (@def:chf-characteristic). Nó có $\varphi(0) = 1$ và $\lvert \varphi \rvert \le 1$, nó liên tục đều, và $\varphi_{aX + b}(t) = e^{itb} \varphi_X(at)$ (@prop:chf-basic). Tổng của các biến độc lập nhân các hàm đặc trưng với nhau (@prop:chf-sum).
- Bảng của @prop:chf-table cho các phân phối Bernoulli, nhị thức, Poisson, đều, mũ, chuẩn và Cauchy. Các hàm đặc trưng thực nghiệm của các mẫu khớp với bảng với sai số cỡ $1/\sqrt{n}$ (@alg:chf-empirical).
- Công thức nghịch đảo (@thm:chf-inversion) khôi phục $\mu((a, b)) + \frac12 \mu(\{a\}) + \frac12 \mu(\{b\})$ từ $\varphi$, nên hàm đặc trưng xác định phân phối (@thm:chf-uniqueness). Một $\varphi$ khả tích cho một mật độ liên tục (@prop:chf-density), và các nguyên tử là các trung bình của $e^{-ita} \varphi(t)$ (@prop:chf-atoms).
- Cận Taylor $\lvert e^{ix} - \sum_{k \le n} (ix)^k/k! \rvert \le \min(\lvert x \rvert^{n+1}/(n + 1)!, 2 \lvert x \rvert^n/n!)$ (@prop:chf-taylor-bound) cho $\varphi^{(k)}(0) = i^k \mathbb{E} X^k$ và một khai triển với sai số được kiểm soát khi $\mathbb{E} \lvert X \rvert^n < \infty$ (@thm:chf-moments). Với trung bình $0$ và phương sai $\sigma^2$, $\varphi(t) = 1 - \sigma^2 t^2/2 + o(t^2)$ (@cor:chf-second-order).
- Cận đuôi $\mathbb{P}(\lvert X \rvert > 2/u) \le \frac1u \int_{-u}^{u} (1 - \varphi)$ (@prop:chf-tail-bound) biến tính liên tục tại $0$ thành tính chặt. Định lý liên tục Lévy (@thm:chf-levy-continuity): nếu $\varphi_n \to g$ tại mỗi điểm và $g$ liên tục tại $0$, thì $g$ là một hàm đặc trưng và các phân phối hội tụ yếu. Các phân phối $N(0, n)$ cho thấy điều kiện liên tục tại $0$ là cần thiết.
- Một mgf hữu hạn gần $0$ làm cho $\varphi$ bằng tổng chuỗi Taylor của nó gần mỗi điểm, nên mgf xác định phân phối (@prop:chf-mgf-uniqueness), và sự hội tụ của các mgf kéo theo hội tụ theo phân phối (@prop:chf-mgf-continuity). Phân phối lôga chuẩn và phân phối song sinh của nó có cùng các mômen nhưng là hai phân phối khác nhau.
- Định lý giới hạn trung tâm đúng với mọi phân phối có phương sai hữu hạn và dương (@thm:chf-clt), nhờ @lem:chf-power-gap và khai triển cấp hai. Các phân phối nhị thức với $np_n \to \lambda$ tiến tới phân phối Poisson (@prop:chf-poisson-limit).
- Với các vectơ ngẫu nhiên, $\varphi_X(t) = \mathbb{E} e^{i \langle t, X \rangle}$ xác định phân phối và nhận biết tính độc lập (@prop:chf-vector-uniqueness). Phương pháp Cramér-Wold (@thm:chf-cramer-wold): các vectơ hội tụ theo phân phối khi và chỉ khi mọi hình chiếu của chúng hội tụ theo phân phối. Các hàm đặc trưng chính là các hàm liên tục xác định dương với $\varphi(0) = 1$ (@prop:chf-bochner), và các hỗn hợp hàm tam giác là hàm đặc trưng (@prop:chf-polya), trong đó có $e^{-\lvert t \rvert}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi_X$, $\varphi_\mu$ | hàm đặc trưng của $X$ hoặc của phân phối $\mu$ | @sec:chf-definition |
| $\overline{z}$ | số phức liên hợp của $z$ | @sec:chf-why |
| $\operatorname{sgn}(\theta)$ | dấu của $\theta$: $1$, $0$ hoặc $-1$ | @sec:chf-inversion |
| $S(T)$ | tích phân sin $\int_0^T \frac{\sin x}{x} \, dx$ | @sec:chf-inversion |
| $R_n(x)$ | sai số $e^{ix} - \sum_{k \le n} (ix)^k / k!$ | @sec:chf-moments |
| $(x)_+$ | $\max(x, 0)$ | @sec:chf-vectors |
| $\langle t, X \rangle$ | hình chiếu $t_1 X_1 + \cdots + t_d X_d$ | @sec:chf-vectors |
