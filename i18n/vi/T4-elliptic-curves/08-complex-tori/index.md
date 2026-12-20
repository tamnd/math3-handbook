---
title: "Xuyến phức và hàm Weierstrass"
source: content/T4-elliptic-curves/08-complex-tori/index.md
source_hash: "01549b69"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{C}$, đường cong $y^2 + y = x^3 - x$ là một hình bình hành có các cạnh đối diện được dán với nhau, và cộng các điểm là cộng các số phức. Điểm $(0, 0)$ nằm tại $z \approx 0.9296 + 1.2257i$, còn $2(0, 0) = (1, 0)$ nằm tại $2z$, rút gọn theo một chu kỳ (@fig:ctor-opening).

::: figure fig:ctor-opening {fig=t4-ctor-opening width=0.95}
Trái: hình chữ nhật chu kỳ của $y^2 + y = x^3 - x$, với các cạnh $\omega_1 \approx 2.9935$ và $\omega_2 \approx 2.4514i$ (các chu kỳ của dàn của nó, @sec:ctor-periods). Cạnh đáy và đường giữa đi qua $\omega_2/2$ được vẽ đậm. Phải: các điểm thực của đường cong, gồm nhánh và ô van. Ánh xạ $z \mapsto (\wp(z), \wp'(z))$, theo sau là một phép đổi tọa độ, đưa cạnh đáy lên nhánh và đường giữa lên ô van. Nó đưa điểm được đánh dấu $z_P$ tới $P = (0, 0)$ và $2z_P$ tới $2P = (1, 0)$.
:::

N5, Chương 13, đã dựng phần giải tích: một dàn $\Lambda$ cho hàm Weierstrass $\wp$, và $z \mapsto (\wp(z), \wp'(z))$ ánh xạ mặt xuyến $\mathbb{C}/\Lambda$ lên một đường cong bậc ba. Chương này đi theo chiều ngược lại và biến bức tranh ấy thành một công cụ cho số học.

Mọi đường cong eliptic trên $\mathbb{C}$ đều đến từ một dàn, duy nhất sai khác một thừa số phức. Mặt xuyến cho thấy ngay rằng $E[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$, trên đó Galois tác động bằng các ma trận $2 \times 2$. AGM tính chu kỳ thực, bằng $5.98691729\ldots$ với đường cong ở trên, là đại lượng mà giả thuyết Birch và Swinnerton-Dyer cần đến. Các điểm thực tạo thành một hoặc hai đường tròn, các ánh xạ giữa các mặt xuyến là các phép nhân $z \mapsto \alpha z$, và mục cuối liên kết mặt xuyến với khái niệm giống của G3.

## Mục tiêu

Sau chương này, bạn có thể:

- đưa một phương trình Weierstrass về dạng $Y^2 = 4X^3 - g_2X - g_3$, và chứng minh rằng bất biến j của nó là bất biến j của dàn của nó;
- mô tả $E[n]$ trên $\mathbb{C}$ và tính tác động Galois trên $E[2]$;
- tính các chu kỳ của một đường cong thực bằng AGM, và mô tả $E(\mathbb{R})$ trên mặt xuyến;
- tìm mọi ánh xạ chỉnh hình giữa hai mặt xuyến.

## Kiến thức cần có

Từ N5, Chương 13, bạn cần toàn bộ chương: [[period-lattice|dàn]] (@def:ell-lattice), [[weierstrass-p-function|hàm Weierstrass]] (@def:ell-wp) cùng phương trình vi phân của nó (@eq:ell-differential-equation) và đường cong của một [[complex-torus|xuyến phức]] (@prop:ell-torus-curve). Bạn cũng cần [[j-invariant|bất biến j]] của một dàn (@def:ell-j-invariant), định lý đều hóa (@thm:ell-uniformization) và [[arithmetic-geometric-mean|trung bình cộng-nhân]] (@def:ell-agm, @thm:ell-agm-period). Từ Chương 2 bạn cần các phương trình Weierstrass (@def:glaw-weierstrass), các bất biến của chúng (@def:glaw-discriminant, @def:glaw-j-invariant), các phép đổi biến chấp nhận được (@def:glaw-change) và luật nhóm (@def:glaw-group). Từ Chương 3 bạn cần [[torsion-point|các điểm xoắn]] (@def:tors-torsion-point) và [[division-polynomial|các đa thức chia]] (@def:tors-division-polynomial). Từ A5 bạn cần [[galois-group|nhóm Galois]] của một mở rộng (@def:ftgt-galois-group). Từ N2, Chương 14, bạn cần [[torus|mặt xuyến]] như một mặt (@eq:surf-torus).
