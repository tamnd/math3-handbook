---
title: Công thức tích phân Cauchy và các hệ quả
source: content/N5-complex-analysis/04-integral-formula/index.md
source_hash: "e7d25829"
translator: agent
reviewed_by: ""
---

Cho $f$ chỉnh hình trên một lân cận của đĩa đơn vị đóng, và cho $z$ là một điểm bên trong đường tròn đơn vị. Định lý Cauchy, áp dụng cho thương $f(\zeta)/(\zeta - z)$, cho giá trị $f(z)$ dưới dạng một tích phân trên đường tròn. Tích phân này là một trung bình của các giá trị của $f$ trên đường tròn với các trọng số $1/(\zeta - z)$, và @fig:cif-opening vẽ các trọng số này. Tại tâm mọi điểm của đường tròn được tính như nhau. Gần đường tròn, các giá trị gần nhất được tính nhiều nhất.

::: figure fig:cif-opening {fig=n5-cif-opening width=1}
(a) Đường tròn đơn vị và ba điểm $z = 0$, $0.5$ và $0.8$ bên trong nó. (b) Với $\zeta = e^{it}$, công thức nhân $f(\zeta) \, d\zeta$ với $1/(\zeta - z)$, và hình vẽ môđun của thừa số này với ba điểm. Với $z = 0$ mọi điểm của đường tròn được tính như nhau. Khi $z$ tiến về phía đường tròn, các giá trị của $f$ gần $z$ được tính nhiều hơn, tới mức $1/(1 - z)$, và các giá trị ở phía bên kia được tính ít hơn.
:::

Chỉ một công thức này đã thay đổi cả lý thuyết. Biến $z$ chỉ xuất hiện trong thừa số $1/(\zeta - z)$, và thừa số này là một chuỗi hình học theo $z$. Vậy một hàm chỉnh hình có đạo hàm mọi cấp và có chuỗi Taylor trên mọi đĩa trong miền xác định của nó. Cận của tích phân cho các cận của mọi đạo hàm. Từ đó suy ra định lý Liouville, một chứng minh của định lý cơ bản của đại số, tính cô lập của các không điểm, định lý đồng nhất và nguyên lý môđun cực đại. Chương kết thúc bằng chứng minh của Dixon cho định lý Cauchy với chu trình và bằng một chương trình tính các hệ số Taylor từ các giá trị trên một đường tròn.

## Mục tiêu

Sau chương này bạn có thể:

- tính các tích phân dạng $\oint f(\zeta) (\zeta - z)^{-n-1} \, d\zeta$ bằng công thức Cauchy cho $f$ và các đạo hàm của nó;
- chứng minh rằng một hàm chỉnh hình là giải tích, và tìm bán kính của chuỗi Taylor của nó từ khoảng cách tới điểm kỳ dị gần nhất;
- dùng các ước lượng Cauchy để chứng minh định lý Liouville và dạng đa thức của nó, và chứng minh định lý cơ bản của đại số;
- chứng minh một hàm là chỉnh hình bằng định lý Morera, và chứng minh rằng giới hạn đều địa phương của các hàm chỉnh hình là chỉnh hình;
- tìm cấp của một không điểm, và dùng định lý đồng nhất để mở rộng các đồng nhất thức từ đường thẳng thực ra mặt phẳng;
- xác định vị trí của cực đại và cực tiểu của $|f|$ trên một tập compact bằng nguyên lý môđun cực đại;
- phát biểu và chứng minh định lý Cauchy và công thức Cauchy cho chu trình bằng lập luận của Dixon;
- tính các hệ số Taylor bằng công thức Cauchy rời rạc, và chọn bán kính và số điểm dựa trên sự chồng phổ và sai số làm tròn.

## Kiến thức cần có

Từ Chương 3 bạn cần tích phân chu tuyến và ước lượng của nó, định lý Cauchy trên một đĩa với một điểm ngoại lệ, định lý Goursat và chỉ số của một đường cong (@thm:cint-estimate, @thm:cint-cauchy-disc, @thm:cint-goursat, @def:cint-index, @thm:cint-index-integer, @thm:cint-general). Từ Chương 2 bạn cần chuỗi lũy thừa và đạo hàm của chúng (@thm:cps-holomorphic, @prop:cps-m-test). Từ Chương 1 bạn cần hàm chỉnh hình và phương trình Cauchy-Riemann (@def:hol-holomorphic, @thm:hol-cauchy-riemann). Từ N3 bạn cần tính compact, tính liên thông và hội tụ đều (@thm:cpt-heine-borel, @def:mcon-connected, @thm:mcont-heine-cantor, @def:nsp-uniform-convergence, @thm:nsp-uniform-limit).
