---
title: "Tóm tắt"
source: content/N15-several-complex-variables/06-levi-problem/summary.md
source_hash: "650bc0c8"
translator: agent
reviewed_by: ""
---

- Cho $\Omega$ là miền giả lồi, $K \subset \Omega$ là tập compact và $a$ là một điểm ở ngoài bao đa điều hòa dưới. Khi đó với mỗi $\varepsilon > 0$, có một $F \in \mathcal{O}(\Omega)$ với $F(a) = 1$ và $\lvert F \rvert \le \varepsilon$ trên $K$ (@lem:lvpb-separate). Vậy hai bao của $K$ bằng nhau (@cor:lvpb-hulls).
- Đối với một tập mở trong $\mathbb{C}^n$, ba tính chất sau tương đương với nhau: là miền chỉnh hình, lồi chỉnh hình, và giả lồi. Đối với một biên thuộc lớp $C^2$, điều kiện Levi là dạng thứ tư (@thm:lvpb-levi).
- Tính chất là miền chỉnh hình là một tính chất địa phương của biên (@cor:lvpb-local), và được giữ khi lấy hợp tăng (@cor:lvpb-union).
- Nếu $K = \hat K_\Omega$ và $\Omega$ giả lồi thì các hàm chỉnh hình ở gần $K$ là giới hạn đều trên $K$ của các hàm trong $\mathcal{O}(\Omega)$ (@thm:lvpb-runge). Trong mặt phẳng, $K$ lồi đa thức khi và chỉ khi $\mathbb{C} \setminus K$ liên thông (@cor:lvpb-runge-plane). @prop:lvpb-runge-pair cho tiêu chuẩn dùng bao để nhận biết các cặp Runge.
- Nếu trên $\Omega$ phương trình $\bar\partial u = f$ giải được với các dạng trơn, đóng kiểu $(0, 1)$, thì các hàm chỉnh hình thác triển được từ lát cắt $z_n = 0$ (@thm:lvpb-hyperplane), và mỗi bài toán Cousin thứ nhất đều có nghiệm (@thm:lvpb-cousin-one). Với $n = 2$, một tập $\Omega$ như vậy là miền chỉnh hình (@prop:lvpb-converse).
- Một trọng có cực điểm $2(n + k) \log \lvert z - a \rvert$ buộc mọi đạo hàm đến cấp $k$ bằng 0 (@lem:lvpb-jet). Vậy ta có thể cho trước giá trị và đạo hàm tại các điểm không có điểm giới hạn trong $\Omega$ (@thm:lvpb-interpolation).
- Trên một miền giả lồi $\Omega$, một bài toán Cousin thứ hai có nghiệm khi và chỉ khi bài toán đó có nghiệm gồm các hàm liên tục (@thm:lvpb-cousin-two). Trong ví dụ của Oka, bài toán không có nghiệm như vậy (@ex:lvpb-oka).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat K_\Omega$ | bao của $K$ ứng với các hàm trong $\mathcal{O}(\Omega)$ | @sec:lvpb-separate |
| $\hat K_\Omega^{\mathrm{psh}}$ | bao của $K$ ứng với các hàm đa điều hòa dưới | @sec:lvpb-separate |
| $\varphi_t$ | trọng có tham số $t$ | @sec:lvpb-separate |
| $E_m(\alpha)$ | sai số nhỏ nhất đối với $\frac1z$ và các đa thức có bậc không quá $m$ trên một cung | @sec:lvpb-runge |
| $\omega$ | lát cắt $\{ z' : (z', 0) \in \Omega \}$ | @sec:lvpb-cousin |
| $g_{ij}$ | hiệu $m_i - m_j$, hoặc thương $f_i / f_j$ | @sec:lvpb-cousin, @sec:lvpb-cousin-two |
| $\phi_k$ | một phân hoạch đơn vị trơn | @sec:lvpb-cousin |
| $n_h(\theta)$ | số vòng quay của $h$ trên một đường tròn của hình xuyến | @sec:lvpb-cousin-two |
