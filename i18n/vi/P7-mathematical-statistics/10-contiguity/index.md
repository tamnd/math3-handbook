---
title: "Tính liền kề và tính chuẩn tiệm cận địa phương"
source: content/P7-mathematical-statistics/10-contiguity/index.md
source_hash: "a36a6395"
translator: agent
reviewed_by: ""
---

Một kiểm định cho giả thuyết rằng đồng xu cân đối có lực $0.64$ tại $p = 0.6$ với $100$ lần tung, và cũng có lực đó tại $p = 0.55$ với $400$ lần tung (@fig:cgla-coin). Chương này giải thích vì sao như vậy, và ở gần một giả thuyết thì có thể đạt được lực bằng bao nhiêu.

::: figure fig:cgla-coin {fig=p7-cgla-coin width=0.98 panels=2}
Lực của kiểm định tốt nhất có kích thước $0.05$ cho giả thuyết đồng xu cân đối, với $n = 25$ (đường chấm), $100$ (đường nét đứt) và $400$ (đường liền) lần tung. (a) Theo xác suất $p$ của mặt ngửa. (b) Theo $h$, với $p = \frac12 + h/\sqrt n$. Đường dày, màu nhạt là giới hạn $\Phi(2h - 1.645)$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- dựa vào phân phối giới hạn của tỉ số hợp lý để quyết định xem hai dãy phân phối có liền kề hay không;
- tìm phân phối giới hạn của một thống kê dưới một giả thuyết đối ở gần từ một phân phối giới hạn dưới giả thuyết;
- chỉ ra rằng một mô hình có tính chuẩn tiệm cận địa phương, và sử dụng tính chất đó;
- so sánh các kiểm định qua hệ số góc của chúng, và tìm cỡ mẫu từ các hệ số góc;
- nói được lực giới hạn nào mà không kiểm định nào có thể vượt qua nếu nó giữ mức ở gần $\theta_0$.

## Kiến thức cần có

Các chương 1 đến 6: @lem:smod-regular-vector, @def:unbi-regular, @lem:unbi-interchange, @thm:unbi-u-variance, @def:umpt-hellinger, @prop:umpt-error-sum, @prop:umpt-affinity-bounds, @eq:dlth-pythagoras, @eq:dlth-wilcoxon, @thm:dlth-hajek-projection, @thm:dlth-rank, @thm:dlth-wilks. P2: @thm:hyt-neyman-pearson, @prop:sdist-quantile-asymptotic, @def:perm-are, @prop:perm-are-sign, @eq:perm-are-wilcoxon, @lem:perm-walsh, @thm:perm-hodges-lehmann-bound, @def:nlm-noncentral-chi-squared. P3: @thm:wconv-prokhorov, @thm:wconv-portmanteau, @thm:wconv-mapping, @thm:wconv-slutsky, @prop:wconv-ui-means, @thm:lind-multivariate, @thm:lind-lindeberg-feller, @prop:slaw-iid-truncation, @thm:cexp-disintegration.

Trong chương này, $\varphi_0$ và $\Phi$ là mật độ và hàm phân phối của $N(0, 1)$, và $z_\alpha = \Phi^{-1}(1 - \alpha)$. Chữ $h$ là tham số địa phương. Chữ $H$ là một khoảng cách Hellinger hoặc một tập tham số.

Các chương trình nằm trong `examples/P7/local/`.
