---
title: "Tóm tắt"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/summary.md
source_hash: "02dd61da"
translator: agent
reviewed_by: ""
---

- Một đường trắc địa là một đường cong với $D_t \gamma' = 0$ (@def:rgeo-geodesic). Trong một bản đồ, đó là @eq:rgeo-geodesic. Tốc độ của nó không đổi, và các phép đẳng cự biến đường trắc địa thành đường trắc địa.
- Với mỗi $v \in TM$ có đúng một đường trắc địa $\gamma_v$ trên một khoảng lớn nhất. Các đường cong $\gamma_v'$ là dòng của một trường trơn trên $TM$. Trên một đa tạp compact, chúng xác định với mọi thời gian (@thm:rgeo-geodesic-flow).
- Các đường trắc địa của $\mathbb{R}^n$, $S^n$ và $\mathbb{H}^n$ được cho bởi @eq:rgeo-models.
- Ánh xạ $\exp_p(v) = \gamma_v(1)$ là một vi phôi gần $0$, với đạo hàm $1$ tại $0$ (@prop:rgeo-exp-local). Gần mỗi điểm, có một bán kính dùng được cho mọi tâm (@lem:rgeo-uniformly-normal).
- Trong tọa độ chuẩn tắc, $g_{ij} = \delta_{ij}$ và $\Gamma^k_{ij} = 0$ tại tâm (@prop:rgeo-normal-coordinates).
- Một phép đẳng cự địa phương của một đa tạp liên thông được xác định bởi giá trị và đạo hàm của nó tại một điểm (@thm:rgeo-isometry-rigidity). Các thành phần của tập điểm bất động của một phép đẳng cự là hoàn toàn trắc địa (@prop:rgeo-fixed-set).
- Các tia từ $p$ luôn vuông góc với các mặt cầu trắc địa (@thm:rgeo-gauss-lemma). Vậy trong một hình cầu chuẩn tắc, các đường trắc địa xuyên tâm là các đường cong ngắn nhất, và $d(p, \exp_p v) = |v|$ (@thm:rgeo-locally-shortest).
- Các đoạn ngắn của đường trắc địa là ngắn nhất, và các đường cong ngắn nhất có tốc độ không đổi là các đường trắc địa (@cor:rgeo-shortest-is-geodesic). Trên một đa tạp compact, $\operatorname{inj}(M) > 0$ (@prop:rgeo-injectivity-compact).
- Biến phân bậc nhất @eq:rgeo-first-variation cho thấy các đường cong tới hạn của năng lượng là các đường trắc địa (@cor:rgeo-critical). Các đường cong ngắn nhất giữa các đa tạp con vuông góc với chúng (@cor:rgeo-perpendicular).
- Các hình cầu nhỏ là lồi mạnh (@thm:rgeo-convex). Vậy mỗi đa tạp có một phủ tốt (@cor:rgeo-good-cover).
- Một trường Killing $X$ cho hằng số $\langle X, \gamma' \rangle$ (@prop:rgeo-killing-clairaut). Với một mêtric song bất biến, các đường trắc địa là $g \exp(tX)$ (@prop:rgeo-lie-group).
- Một đường trắc địa ngang tại một thời điểm thì luôn ngang, và nó chiếu thành một đường trắc địa (@prop:rgeo-horizontal). Mọi đường trắc địa của $\mathbb{CP}^n$ đều đóng, với độ dài $\pi$ (@ex:rgeo-cpn).
- Các bước cấp $4$ đi theo một đường trắc địa (@alg:rgeo-flow), và các bước Newton tìm một đường giữa hai điểm (@alg:rgeo-shooting).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\gamma_v$ | đường trắc địa có vận tốc $v$ tại thời điểm $0$ | @sec:rgeo-geodesics |
| $UM$ | phân thớ tiếp xúc đơn vị của $M$ | @sec:rgeo-geodesics |
| $\exp_p$ | ánh xạ mũ tại $p$ | @sec:rgeo-exp |
| $B_\rho(p)$ | hình cầu mở của khoảng cách $d$ | @sec:rgeo-gauss |
| $\operatorname{inj}(p)$ | bán kính đơn ánh tại $p$ | @sec:rgeo-gauss |
| $L(c)$ | độ dài của đường cong $c$ | @sec:rgeo-first-variation |
| $E(c)$ | năng lượng của đường cong $c$ | @sec:rgeo-first-variation |
