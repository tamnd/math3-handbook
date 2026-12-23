---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/11-restriction/summary.md
source_hash: "a27a0640"
translator: agent
reviewed_by: ""
---

- Một cận $\lVert \hat f \rVert_{L^q(\mu)} \le C \lVert f \rVert_p$ cho các giá trị của $\hat f$ trên một mặt (@def:hrs-restriction). Với một siêu phẳng, cận này chỉ đúng với $p = 1$ (@prop:hrs-hyperplane).
- Với $q = 2$ các cận cho $R$, $E$ và $f \mapsto f * \check\mu$ tương đương với nhau (@lem:hrs-tt-star).
- Hàm hằng $1$ trên mặt cầu cho điều kiện $p < \frac{2n}{n+1}$. Một chỏm nhỏ và ống đối ngẫu của nó cho $\frac{n+1}{p'} \le \frac{n-1}{q}$ (@prop:hrs-knapp).
- Với một mặt có độ cong Gauss khác không và $q = 2$, cận đúng khi và chỉ khi $1 \le p \le \frac{2(n+1)}{n+3}$ (@thm:hrs-stein-tomas). Chứng minh cắt nhân dọc theo một biến, nội suy trên mỗi lát cắt, và cộng các lát cắt bằng bất đẳng thức Hardy-Littlewood-Sobolev.
- Với $\partial_t u = i\Delta u$ chuẩn của $u$ trong $L^q(\mathbb{R}^{n+1})$, $q = \frac{2(n+2)}{n}$, không quá $C \lVert f \rVert_2$ (@thm:hrs-strichartz). Các hằng số tốt nhất là $12^{-1/12}$ với $n = 1$ và $2^{-1/2}$ với $n = 2$.
- Với các đường cong có độ cong trong mặt phẳng, cận đúng khi $p < \frac43$ và $q \le \frac{p'}{3}$ (@thm:hrs-plane).
- Với $p \le \frac{2(n+1)}{n+3}$ và với các số mũ liên hợp, các trung bình Bochner-Riesz cấp $a > a(p)$ bị chặn trên $L^p$ (@thm:hrs-bochner-riesz).
- Nếu các tần số của $P$ là các điểm nguyên trên cùng một đường tròn, thì $\lVert P \rVert_4 \le 3^{1/4} \lVert P \rVert_2$ (@thm:hrs-zygmund).
- Ta dùng @alg:hrs-extension để tính $Eg$ trên đường tròn bằng một tổng, và dùng @alg:hrs-energy để tính lũy thừa bậc bốn của chuẩn $L^4$ bằng cách đếm.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Rf$ | hạn chế của $\hat f$ lên một mặt | @sec:hrs-tt-star |
| $Eg$ | thác triển của một hàm $g$ trên một mặt | @sec:hrs-tt-star |
| $\check\mu$ | biến đổi ngược của một độ đo $\mu$ | @sec:hrs-tt-star |
| $S_\delta$ | một chỏm bán kính $\delta$ trên mặt cầu đơn vị | @sec:hrs-necessary |
| $B_R^a f$ | trung bình Bochner-Riesz cấp $a$ với bán kính $R$ | @sec:hrs-bochner-riesz |
| $m_a$, $K_a$ | nhân tử $(1 - \lvert \xi \rvert^2)^a$ trên hình cầu đơn vị và nhân của nó | @sec:hrs-bochner-riesz |
