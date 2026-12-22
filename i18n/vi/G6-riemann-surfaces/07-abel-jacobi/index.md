---
title: "Định lý Abel-Jacobi"
source: content/G6-riemann-surfaces/07-abel-jacobi/index.md
source_hash: "8b684da4"
translator: agent
reviewed_by: ""
---

Trên một xuyến $\mathbb{C}/\Lambda$, vi phân $dz$ không có không điểm, và tích phân của nó từ một điểm gốc đến $p$ trả lại chính điểm $p$, sai khác một chu kỳ. @fig:ajac-opening minh họa điều này. Một mặt giống $g$ có $g$ vi phân chỉnh hình độc lập. Các tích phân của chúng gộp lại cho một vectơ trong $\mathbb{C}^g$, xác định sai khác một lưới các chu kỳ. Từ đó ta có một ánh xạ từ mặt vào một xuyến có số chiều phức $g$, đó là đa tạp Jacobi. Ánh xạ này cho biết những ước bậc $0$ nào là ước của các hàm. Chương 5 để ngỏ câu hỏi này khi $g \geq 2$.

::: figure fig:ajac-opening {fig=g6-ajac-opening width=1}
Tích phân của $dz$ trên xuyến $\mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$. (a) Hai đường đi từ $p_0$ đến $p$ trên xuyến. Đường liền nét thì ngắn. Đường nét đứt đi một vòng quanh xuyến rồi mới tới $p$. (b) Các phép nâng của hai đường đi lên mặt phẳng kết thúc tại hai điểm sai khác nhau chu kỳ $1$. Vậy $\int_{p_0}^p dz$ xác định sai khác một chu kỳ, và modulo $\Lambda$ nó bằng $p - p_0$.
:::

Các Mục 7.1 đến 7.3 nghiên cứu xuyến, một cách chọn chuẩn gồm $2g$ chu trình, và các hệ thức giữa các chu kỳ. Mục 7.4 định nghĩa đa tạp Jacobi và ánh xạ Abel-Jacobi. Mục 7.5 chứng minh định lý Abel. Mục 7.6 chứng minh định lý nghịch đảo và chứng minh rằng mỗi mặt compact giống $1$ là một xuyến. Mục 7.7 dựng hàm theta của một ma trận chu kỳ, và Mục 7.8 là một liên kết tới các đường cong eliptic.

## Mục tiêu

Sau chương này bạn có thể:

- tìm số giao của các chu trình, và tìm một cơ sở đồng điều chính tắc của $y^2 = h(x)$;
- suy ra các hệ thức song tuyến, và chứng minh rằng ma trận chu kỳ đối xứng và có phần ảo xác định dương;
- tính ma trận chu kỳ bằng tay cho một xuyến và cho $y^2 = x^5 - 1$, và bằng gói Go `periodmatrix`;
- định nghĩa lưới chu kỳ, đa tạp Jacobi và ánh xạ Abel-Jacobi;
- chứng minh cả hai chiều của định lý Abel, và dùng tích phân để quyết định một ước có là ước chính hay không;
- mô tả lũy thừa đối xứng bằng các bản đồ, chứng minh định lý nghịch đảo Jacobi, và chứng minh rằng một mặt compact giống $1$ là một xuyến;
- chứng minh các tính chất cơ bản của hàm theta Riemann, và tìm các không điểm của nó khi giống bằng $1$.

## Kiến thức cần có

Từ G5, bạn cần đồng điều của các mặt (@cor:shom-h1-examples), các từ của đa giác (@def:cw-polygon-word), tích cup trên một mặt (@prop:cup-surfaces) và đối ngẫu Poincaré (@thm:pdual-closed). Từ G4, bạn cần định lý de Rham (@thm:drc-de-rham) và đối ngẫu Poincaré cho các dạng (@prop:drc-poincare-duality). Từ cuốn sách này, bạn cần giống (@def:rsurf-genus), các chu kỳ (@def:sdf-period, @thm:sdf-period-map), định lý Stokes (@eq:sdf-stokes), các vi phân trên $y^2 = h(x)$ (@prop:sdf-hyperelliptic-differentials), @thm:hodg-dimension, @cor:hodg-dbar, nhóm lớp ước (@eq:divl-class-group) và định lý Riemann-Roch (@thm:rroc-riemann-roch). Từ N5, bạn cần các hàm eliptic và nguyên lý acgumen.
