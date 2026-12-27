---
title: "Kiểm định nhiều giả thuyết và thủ tục Benjamini-Hochberg"
source: content/P7-mathematical-statistics/09-multiple-testing/index.md
source_hash: "3d05d873"
translator: agent
reviewed_by: ""
---

Một thử nghiệm báo cáo mười lăm giá trị p. Nếu so sánh từng giá trị với $0.05$ thì có chín khác biệt “có ý nghĩa thống kê”, nhưng mười lăm kiểm định cũng là mười lăm lần có thể mắc sai lầm. @fig:mltp-fifteen cho thấy ba quy tắc chặt hơn, và ba quy tắc này không cho cùng một kết quả. Chương này chứng minh mỗi quy tắc bảo đảm điều gì, và bảo đảm đó đúng dưới kiểu phụ thuộc nào giữa các kiểm định.

::: figure fig:mltp-fifteen {fig=p7-mltp-fifteen width=0.8}
Chín giá trị p nhỏ nhất của @eq:mltp-fifteen theo hạng $k$, cùng với các ngưỡng của ba quy tắc: $\frac{0.05 k}{15}$ của Benjamini và Hochberg (đường liền nét), $\frac{0.05}{16 - k}$ của Holm và Hochberg (đường đứt nét) và $\frac{0.05}{15}$ của Bonferroni (đường xám). Điểm thứ tư chỉ nằm dưới đường liền nét.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- xây dựng một quy tắc cho nhiều giả thuyết từ các kiểm định cho giao của chúng;
- áp dụng các quy tắc Holm, Hochberg, Benjamini-Hochberg, Benjamini-Yekutieli và Storey, và nói được mỗi quy tắc cần điều kiện gì;
- chứng minh rằng thủ tục Benjamini-Hochberg kiểm soát tỉ lệ phát hiện sai kỳ vọng, và nói được tỉ lệ này không bảo đảm điều gì;
- phân biệt tỉ lệ ở đuôi với tỉ lệ địa phương;
- tìm xem một hiệu ứng trong $m$ hiệu ứng phải lớn đến mức nào thì một kiểm định mới nhận ra được nó;
- đưa ra các khoảng tin cậy cho những tham số được chọn dựa vào dữ liệu;
- tính các giá trị p hiệu chỉnh.

## Kiến thức cần có

Chương 4: @thm:umpt-generalized. P1: @thm:union-bound, @thm:chebyshev-inequality. P2: @thm:desc-glivenko-cantelli, @def:hyt-fwer, @thm:hyt-p-uniform, @alg:hyt-holm, @prop:hyt-holm, @thm:hyt-duality, @pit:cint-selected, @prop:cint-bonferroni. P3: @prop:pspace-quantile-sample, @thm:wconv-slutsky, @thm:chf-clt, @prop:lind-gaussian-linear, @prop:lind-uncorrelated-independent, @thm:cexp-disintegration, @thm:mart-optional-stopping, @thm:mart-doob-maximal, @prop:brown-gaussian-tail.

Trong chương này, $\varphi_0$ và $\Phi$ là mật độ và hàm phân phối của $N(0, 1)$, $\phi$ là một kiểm định nhận giá trị trong $[0, 1]$, và $z_\alpha$ là điểm có xác suất $\alpha$ ở bên phải nó. Mức của một kiểm định là $\alpha$, còn mức của một tỉ lệ là $q$.

Các chương trình nằm trong `examples/P7/manytests/`.
