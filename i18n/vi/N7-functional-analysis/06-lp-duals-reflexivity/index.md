---
title: Đối ngẫu của các không gian $L^p$ và tính phản xạ
source: content/N7-functional-analysis/06-lp-duals-reflexivity/index.md
source_hash: "e23e5098"
translator: agent
reviewed_by: ""
---

Cho $f(t) = 1 - 2t$ trên $[0, 1]$, xem như một vectơ của $L^3[0, 1]$. Trong các hàm $g$ với $\lVert g \rVert_{3/2} \le 1$, hàm nào làm cho $\int_0^1 f g$ lớn nhất có thể? Bất đẳng thức Hölder chặn tích phân này bởi $\lVert f \rVert_3 = 4^{-1/3} \approx 0.630$. Hàm dấu $g = \operatorname{sgn} f$ cho $\int |f| = \frac12$, và $g = (\frac52)^{2/3} f$ cho khoảng $0.614$. Hàm $g = 4^{2/3} (1 - 2t) |1 - 2t|$ đạt tới cận này. @fig:refl-opening minh họa hàm đó.

::: figure fig:refl-opening {fig=n7-refl-opening width=0.95}
Trái: hàm $f(t) = 1 - 2t$, hàm $g = 4^{2/3} f |f|$ đạt tới cận của bất đẳng thức Hölder, và dấu của $f$, nét đứt. Phải: các tích $f g$ và $f \operatorname{sgn} f = |f|$. Tích phân của chúng là $4^{-1/3} \approx 0.630$ và $\frac12$.
:::

Vậy mỗi $f \ne 0$ trong $L^3$ có một phiếm hàm $h \mapsto \int h g$ với chuẩn $1$, đạt chuẩn của nó tại $f / \lVert f \rVert_3$. Chương này chứng minh chiều ngược lại: mỗi phiếm hàm bị chặn trên $L^p$ với $1 < p < \infty$ có dạng $h \mapsto \int h g$ với đúng một $g \in L^q$. Điều này cũng đúng với $p = 1$ và một độ đo $\sigma$-hữu hạn, nhưng không đúng với $p = \infty$. Khi đó các không gian $L^p$ với $1 < p < \infty$ là phản xạ: phép nhúng chính tắc vào song đối ngẫu là toàn ánh. Nửa sau của chương nghiên cứu các không gian phản xạ. Tính lồi đều kéo theo tính phản xạ, và trong một không gian phản xạ, mỗi phiếm hàm đạt chuẩn của nó.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm hàm của $L^q$ đạt chuẩn của một vectơ của $L^p$, và tính chuẩn của một phiếm hàm trên $L^p$;
- chứng minh rằng đối ngẫu của $L^p$ là $L^q$ với $1 < p < \infty$, bằng định lý Radon-Nikodym, và đối ngẫu của $L^1$ là $L^\infty$ với một độ đo $\sigma$-hữu hạn;
- chỉ ra rằng đối ngẫu của $L^\infty[0, 1]$ lớn hơn $L^1[0, 1]$;
- quyết định những không gian cổ điển nào là phản xạ, và chứng minh rằng $\ell^1$, $c_0$, $\ell^\infty$, $L^1[0, 1]$ và $C[0, 1]$ không phản xạ;
- chứng minh rằng một không gian lồi đều là phản xạ, và tính môđun lồi của $\ell^p$ trong mặt phẳng;
- chuyển tính phản xạ sang các không gian con đóng, các không gian thương, các không gian đối ngẫu và các không gian đẳng cấu;
- tìm các phiếm hàm không đạt chuẩn của chúng, và một không gian con đóng không có điểm gần nhất.

## Kiến thức cần có

Từ N6 bạn cần các không gian $L^p(\mu)$ (@def:lsp-space), bất đẳng thức Hölder cùng trường hợp dấu bằng của nó (@thm:lsp-holder), các lớp trù mật của @thm:lsp-dense, và định lý Radon-Nikodym (@thm:radn-radon-nikodym). Từ Chương 1 bạn cần tính lồi đều và định lý Clarkson (@def:bsp-uniformly-convex, @prop:bsp-clarkson), các không gian thương (@def:bsp-quotient-norm) và các phép đẳng cấu (@def:bsp-isomorphism). Từ Chương 3 bạn cần không gian đối ngẫu và các đối ngẫu của $c_0$, $\ell^1$ và $\ell^p$ (@def:bop-dual, @thm:bop-dual-ell1, @thm:bop-dual-ellp). Từ Chương 4 bạn cần các phiếm hàm đạt chuẩn (@thm:hahn-norming), song đối ngẫu (@def:hahn-bidual) và các giới hạn Banach (@def:hahn-banach-limit).

Các vô hướng là số thực. Một độ đo $\mu$ sống trên một không gian đo được $(\Omega, \mathcal{A})$, và $p$ và $q$ là các số mũ liên hợp, $\frac1p + \frac1q = 1$, với $q = \infty$ khi $p = 1$.
