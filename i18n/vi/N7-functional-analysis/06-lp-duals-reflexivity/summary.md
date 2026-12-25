---
title: Tóm tắt
source: content/N7-functional-analysis/06-lp-duals-reflexivity/summary.md
source_hash: "d7ea76bf"
translator: agent
reviewed_by: ""
---

- Với $1 < p < \infty$, mỗi $f \ne 0$ trong $L^p$ có một hàm chuẩn hóa $u_f \in L^q$ với $\lVert u_f \rVert_q = 1$ và $\int f u_f = \lVert f \rVert_p$ (@def:refl-norming). Phiếm hàm $\varphi_g(f) = \int f g$ có chuẩn $\lVert g \rVert_q$, đạt được tại đúng $u_g$ (@prop:refl-holder-norm). @alg:refl-norming tính $u_f$ cho một hàm bậc thang.
- Với $1 < p < \infty$ và mọi độ đo, ánh xạ $g \mapsto \varphi_g$ là một đẳng cấu đẳng cự từ $L^q$ lên $(L^p)^*$ (@thm:refl-lp-dual). Chứng minh dùng định lý Radon-Nikodym cho một độ đo hữu hạn, rồi chuyển sang các độ đo $\sigma$-hữu hạn và các độ đo tùy ý. Mật độ của một phiếm hàm có thể tìm được qua $F(x) = \varphi(\mathbf{1}_{[0, x]})$ (@ex:refl-volterra-density).
- Với một độ đo $\sigma$-hữu hạn, đối ngẫu của $L^1$ là $L^\infty$ (@thm:refl-l1-dual), và khi không có tính $\sigma$-hữu hạn, điều này có thể sai (@ex:refl-infinite-atom). Đối ngẫu của $L^\infty[0, 1]$ lớn hơn $L^1[0, 1]$: một giới hạn Banach của các trung bình gần $0$ là một phiếm hàm không cho bởi bất kỳ $h \in L^1$ nào (@prop:refl-linfty-dual). Đối ngẫu của $L^\infty(\mu)$ là $\operatorname{ba}(\mu)$, không gian các hàm tập cộng tính bị chặn (@thm:refl-ba).
- Một không gian định chuẩn là phản xạ khi phép nhúng chính tắc $J$ của nó là toàn ánh lên $X^{**}$ (@def:refl-reflexive). Các không gian $L^p$ và $\ell^p$ với $1 < p < \infty$ là phản xạ (@prop:refl-ellp). Song đối ngẫu của $c_0$ là $\ell^\infty$ (@prop:refl-c0-bidual). Một không gian phản xạ khả li có đối ngẫu khả li (@lem:refl-separable), và do đó $c_0$, $\ell^1$, $L^1[0, 1]$ và $C[0, 1]$ không phản xạ (@thm:refl-not-reflexive). Không gian James đẳng cự với song đối ngẫu của nó nhưng vẫn không phản xạ.
- Bổ đề Helly tìm các vectơ của $X$ trùng với một vectơ của $X^{**}$ trên hữu hạn phiếm hàm, với chuẩn gần như bằng nhau (@lem:refl-helly). Môđun lồi $\delta_X(\varepsilon)$ đo độ tròn của hình cầu đơn vị (@def:refl-modulus), và @alg:refl-modulus tính nó cho $\ell^p$ trong mặt phẳng. Mỗi không gian Banach lồi đều là phản xạ (@thm:refl-milman-pettis).
- Các không gian con đóng, các không gian đẳng cấu và các không gian thương của các không gian phản xạ là phản xạ (@thm:refl-subspace, @prop:refl-isomorphic, @cor:refl-quotient). Không gian $W^{1,p}$ của các hàm liên tục tuyệt đối có đạo hàm thuộc $L^p$ là phản xạ với $1 < p < \infty$, và không phản xạ với $p = 1$ (@ex:refl-sobolev). Một không gian Banach là phản xạ khi và chỉ khi đối ngẫu của nó phản xạ (@thm:refl-dual-reflexive), nên $\ell^\infty$ và $L^\infty[0, 1]$ không phản xạ.
- Trong một không gian phản xạ, mỗi phiếm hàm bị chặn đạt chuẩn của nó trên hình cầu đơn vị đóng (@prop:refl-attain), và James đã chứng minh điều ngược lại. Trên $C[0, 1]$, phiếm hàm $\int_0^{1/2} f - \int_{1/2}^1 f$ không đạt chuẩn của nó. Khoảng cách từ $x_0$ tới $\ker \varphi$ là $|\varphi(x_0)| / \lVert \varphi \rVert$, và nó đạt được khi và chỉ khi $\varphi$ đạt chuẩn của nó (@prop:refl-no-nearest). @alg:refl-attain tính các điểm gần đạt cực đại trên $C[0, 1]$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $u_f$ | hàm chuẩn hóa của $f$ trong $L^p$, tức hàm $\lvert f \rvert^{p - 1} \operatorname{sgn} f$ chia cho chuẩn của $f$ lũy thừa $p - 1$ | @sec:refl-examples |
| $\varphi_g$ | phiếm hàm $f \mapsto \int f g$ trên $L^p$, với một hàm $g$ trong $L^q$ | @sec:refl-examples |
| $W^{1,p}$ | không gian các hàm liên tục tuyệt đối $f$ trên $[0, 1]$ với $f'$ trong $L^p$, với chuẩn bằng chuẩn của $f$ cộng chuẩn của $f'$ trong $L^p$ | @sec:refl-properties |
| $\operatorname{ba}(\mu)$ | không gian các hàm tập cộng tính bị chặn triệt tiêu trên các tập có độ đo không của một độ đo $\mu$, với biến phân toàn phần | @sec:refl-l1-dual |
| $\delta_X(\varepsilon)$ | môđun lồi của một không gian định chuẩn $X$ | @sec:refl-milman-pettis |
