---
title: "Tóm tắt"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/summary.md
source_hash: "46aa359c"
translator: agent
reviewed_by: ""
---

- Đường tròn là một đường thẳng cải trang nếu ta thêm các điểm ở vô cực: với $\operatorname{char} k \ne 2$ đường tròn xạ ảnh đẳng cấu với $\mathbb{P}^1$ (@ex:mrat-circle). Đường tròn afin bỏ đi $P$ là đường thẳng bỏ đi các điểm có $t^2 = -1$.
- Gần mỗi điểm một hàm chính quy là một thương của các dạng cùng bậc. Một công thức có thể không đủ cho toàn bộ đa tạp (@ex:mrat-two-formulas).
- Trên một đa tạp afin $X$ các hàm chính quy là vành tọa độ $k[X]$, và trên $D(f)$ chúng là $k[X]_f$ (@thm:mrat-affine-regular).
- Các cấu xạ đến một đa tạp afin $Y$ tương ứng với các đồng cấu $k$-đại số $k[Y] \to \mathcal{O}_X(X)$ (@prop:mrat-to-affine). Mặt phẳng bỏ đi gốc tọa độ không là afin (@prop:mrat-punctured).
- Phép nhúng Segre làm cho $\mathbb{P}^n \times \mathbb{P}^m$ thành một đa tạp xạ ảnh, có các tập đóng với các phương trình song thuần nhất (@prop:mrat-segre). Đường chéo và đồ thị là đóng (@prop:mrat-graph).
- Với mọi đa tạp $Y$ phép chiếu $\mathbb{P}^n \times Y \to Y$ chuyển các tập đóng thành các tập đóng (@thm:mrat-complete). Vậy ảnh của các đa tạp xạ ảnh là đóng, và các hàm chính quy trên một đa tạp xạ ảnh bất khả quy là hằng (@cor:mrat-constant).
- Phép nhúng Veronese biến các siêu mặt bậc $d$ thành các thiết diện siêu phẳng (@prop:mrat-veronese).
- Một ánh xạ hữu tỉ của một đa tạp bất khả quy được cho trên một tập mở khác rỗng. Miền xác định của nó được tìm bằng mọi đại diện (@def:mrat-domain).
- Các ánh xạ hữu tỉ trội $X \dashrightarrow Y$ tương ứng với các đồng cấu $k(Y) \to k(X)$ (@thm:mrat-function-fields). Hai đa tạp bất khả quy là song hữu tỉ khi và chỉ khi chúng có các tập mở khác rỗng đẳng cấu với nhau (@cor:mrat-birational).
- Nếu $\operatorname{char} k \ne 2$ thì các mặt bậc hai bất khả quy là hữu tỉ (@prop:mrat-quadric), còn đường bậc ba $y^2 = x^3 - x$ thì không (@prop:mrat-cubic-not-rational). Một đường cong có một ánh xạ trội từ $\mathbb{P}^1$ là hữu tỉ (@cor:mrat-luroth).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{O}_X(U)$ | vành các hàm chính quy trên tập mở $U \subseteq X$ | @sec:mrat-regular |
| $\mathcal{O}_{X,p}$ | vành địa phương của $X$ tại $p$, với iđêan tối đại $\mathfrak{m}_p$ | @sec:mrat-regular |
| $\sigma$, $\Sigma_{n,m}$ | phép nhúng Segre của $\mathbb{P}^n \times \mathbb{P}^m$ và ảnh của nó | @sec:mrat-products |
| $\Delta_Y$, $\Gamma_\varphi$ | đường chéo của $Y$ và đồ thị của $\varphi$ | @sec:mrat-products |
| $\nu_d$ | phép nhúng Veronese bằng mọi đơn thức bậc $d$ | @sec:mrat-veronese |
| $X \dashrightarrow Y$ | một ánh xạ hữu tỉ | @sec:mrat-rational |
| $\operatorname{dom} \varphi$ | miền xác định của $\varphi$ | @sec:mrat-rational |
| $k(X)$ | trường hàm của đa tạp bất khả quy $X$ | @sec:mrat-rational |
| $\kappa$ | phép biến đổi Cremona bậc hai của $\mathbb{P}^2$ | @sec:mrat-rational-varieties |
