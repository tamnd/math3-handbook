---
title: "Phương pháp delta và định lý Wilks"
source: content/P7-mathematical-statistics/06-delta-method/index.md
source_hash: "607cff8d"
translator: agent
reviewed_by: ""
---

Một bảng $2 \times 2$ có ba thống kê kiểm định với cùng một phân phối giới hạn (@fig:dlth-three-tests). Chương này giải thích vì sao. Ta sẽ tìm phân phối giới hạn của các hàm của ước lượng, của phân vị, của hạng và của tỉ số hợp lý.

::: figure fig:dlth-three-tests {fig=p7-dlth-three-tests width=0.85}
Giá trị lớn nhất của hàm log hợp lý của bảng ứng với mỗi giá trị $\beta$ của lôgarit của tỉ số chênh, trừ đi giá trị tại $\hat\beta = 1.504$. Đường nét đứt là tiếp tuyến tại $\beta = 0$. Kiểm định tỉ số hợp lý đo mức giảm $2.567$, kiểm định Wald đo khoảng cách ngang $1.504$, và kiểm định theo hàm điểm đo hệ số góc $3.5$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tìm phân phối giới hạn của một hàm trơn của một ước lượng, kể cả khi đạo hàm bằng $0$;
- viết phân vị, thống kê $U$ và thống kê hạng thành một tổng cộng với một sai số nhỏ;
- chứng minh định lý Wilks, và dùng các kiểm định tỉ số hợp lý, Wald và theo hàm điểm;
- đếm số bậc tự do của thống kê Pearson khi có các tham số được ước lượng;
- kiểm định một tham số nằm trên biên của miền giá trị của nó;
- nói rõ khi nào kiểm định $F$ và bootstrap đúng trong giới hạn, và khi nào chúng thất bại.

## Kiến thức cần có

Chương 3 đến 5: @def:unbi-u-statistic, @thm:unbi-u-variance, @ex:unbi-u-variance, @prop:unbi-information-rules, @ex:umpt-table, @thm:mzes-asymptotic-normal, @cor:mzes-mle, @eq:mzes-local-lln, @eq:mzes-mle-law, @eq:mzes-segment. P2: @prop:sdist-delta-method, @prop:sdist-quantile-asymptotic, @def:hyt-lrt, @thm:hyt-wilks, @pit:hyt-wilks-boundary, @prop:hyt-pearson-df, @prop:hyt-independence-test, @ex:hyt-horse-fit, @thm:hyt-duality, @thm:nlm-idempotent-chi-squared, @eq:nlm-f, @prop:nlm-large-sample, @prop:perm-rank-sum-moments, @prop:perm-u-pairs, @thm:boot-mean-consistent, @thm:boot-max-fails. P3: @thm:wconv-mapping, @thm:wconv-slutsky, @thm:chf-cramer-wold, @thm:lind-multivariate, @thm:lind-lindeberg-feller. N2: @thm:inverse-function. N6: @thm:lsp-dense.

Trong chương này, $\varphi$ là một ánh xạ hoặc một hàm tạo điểm số, còn $\varphi_0$ và $\Phi$ là mật độ và hàm phân phối của $N(0, 1)$. Ma trận $\mathbf{1}_k$ là ma trận đơn vị. Chữ $r$ là hệ số tương quan mẫu, bậc của một hạch hoặc số điều kiện.

Các chương trình nằm trong `examples/P7/asymp/`.
