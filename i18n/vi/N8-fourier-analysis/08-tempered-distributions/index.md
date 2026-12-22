---
title: "Phân bố ôn hòa và biến đổi Fourier của chúng"
source: content/N8-fourier-analysis/08-tempered-distributions/index.md
source_hash: "58c7ed0a"
translator: agent
reviewed_by: ""
---

Hàm Gauss $G_\delta(x) = \delta^{-1/2} e^{-\pi x^2/\delta}$ có diện tích $1$ với mỗi $\delta > 0$. Khi $\delta \to 0$, nó dồn toàn bộ diện tích về điểm $0$. Cùng lúc đó, biến đổi $e^{-\pi \delta \xi^2}$ của nó trải rộng ra, và nó dần tới $1$ tại mọi $\xi$ (@fig:tdis-opening). Vậy một khối lượng đơn vị tại $0$ hẳn phải có biến đổi là hằng số $1$. Một khối lượng đơn vị không phải là một hàm, còn hằng số $1$ không khả tích và cũng không bình phương khả tích. Không phép biến đổi nào của các Chương 5 và 6 áp dụng được cho chúng.

::: figure fig:tdis-opening {fig=n8-tdis-opening width=0.95}
Trái: các hàm Gauss $G_\delta$ với $\delta = 1, \frac14, \frac1{16}$, có độ cao $1, 2, 4$ và diện tích $1$. Phải: các biến đổi $e^{-\pi \delta \xi^2}$ của chúng, rộng dần ra và dần tới hằng số $1$.
:::

Chương này cho cả hai một biến đổi. Các đối tượng là những phân bố ôn hòa, tức các phiếm hàm tuyến tính liên tục trên không gian Schwartz. Chúng bao gồm $L^p$ với mọi $p$, các độ đo hữu hạn, các hàm có độ tăng đa thức, và mọi đạo hàm của những đối tượng này. Cột mốc của tập sách, @thm:tdis-isomorphism, nói rằng phép biến đổi Fourier là một song ánh từ không gian này lên chính nó, liên tục theo cả hai chiều. Trên $L^2$ nó là toán tử unita của định lý Plancherel.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một hàm, một độ đo hay một phân bố có ôn hòa hay không, bằng một cận theo hữu hạn nửa chuẩn Schwartz;
- lấy đạo hàm, nhân, tịnh tiến và lấy tích chập các phân bố ôn hòa bằng cách chuyển mỗi phép toán sang hàm thử;
- tính biến đổi của các delta, các đa thức, các sóng, hàm dấu và giá trị chính của $\frac1x$;
- chứng minh rằng phép biến đổi là một phép đồng phôi yếu-sao của không gian các phân bố ôn hòa, và nói định lý nào cho mỗi bước;
- khai triển một phân bố tuần hoàn thành chuỗi Fourier, và chứng minh rằng lược Dirac là biến đổi của chính nó;
- đo độ trơn bằng các không gian Sobolev $H^s(\mathbb{R}^n)$, và giải $u - \Delta u = f$ bằng một phép chia.

## Kiến thức cần có

Từ Chương 5 bạn cần không gian Schwartz (@def:ftr-schwartz) cùng các nửa chuẩn của nó, định lý bất biến (@thm:ftr-schwartz-invariant), công thức nhân (@thm:ftr-multiplication) và phép nghịch đảo (@thm:ftr-inversion). Từ Chương 6 bạn cần định lý Plancherel (@thm:plch-plancherel) và biến đổi Hilbert (@def:plch-hilbert). Mục 8.6 dùng công thức tổng Poisson (@thm:psum-poisson, @thm:psum-lattice), và Mục 8.7 so sánh với các không gian Sobolev trên đường tròn (@def:ltwo-sobolev). Từ N6 bạn cần định lý hội tụ bị trội (@thm:mct-dominated), định lý Fubini (@thm:fub-fubini), bất đẳng thức Hölder (@thm:lsp-holder), phép làm trơn (@prop:lsp-mollify) và tọa độ cực (@thm:cvar-polar). Từ N7 bạn cần tôpô yếu-sao (@def:wtop-weak-star) và phân bố (@def:lcvx-distribution).

Một số bài tập còn dùng các định lý Riesz-Fréchet (@thm:hilb-riesz-frechet) và Hahn-Banach (@thm:hahn-complex), đối ngẫu của $L^1$ (@thm:refl-l1-dual), định lý đồng nhất (@thm:cif-identity) và tích phân Dirichlet (@prop:res-dirichlet-integral).

Chương 12 của N7 định nghĩa các phân bố trên một tập mở. Ta nhắc lại từ đó những gì cần dùng, với ký hiệu $\delta_a$ của chương ấy cho delta tại $a$ và $\operatorname{pv} \frac1x$ cho giá trị chính (@prop:lcvx-principal-value). Ta viết $T(\varphi)$ cho phép ghép cặp mà N7 viết là $\langle T, \varphi \rangle$, vì $\langle \cdot , \cdot \rangle$ là tích trong ở tập này. Như trước, $\hat \varphi(\xi) = \int \varphi(x) e^{-2\pi i x \cdot \xi} \, dx$ và $\check \varphi(x) = \hat \varphi(-x)$.
