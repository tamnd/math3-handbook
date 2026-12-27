---
title: "Định lý Bernstein-von Mises"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/index.md
source_hash: "82babadc"
translator: agent
reviewed_by: ""
---

Với nhiều mô hình trơn có hữu hạn tham số và khi có nhiều dữ liệu, phân phối hậu nghiệm gần như là phân phối chuẩn của ước lượng hợp lý cực đại (@fig:brvm-coin). Chương này chứng minh điều đó cùng với các điều kiện của nó, và chỉ ra những trường hợp mà kết quả này không còn đúng.

::: figure fig:brvm-coin {fig=p7-brvm-coin width=0.98 panels=3}
Các mật độ cho xác suất ra mặt ngửa $\theta$ của một đồng xu có $30$ phần trăm mặt ngửa trong $n$ lần tung: mật độ hậu nghiệm ứng với tiên nghiệm đều (nét liền) và mật độ của $N(0.3, 0.21/n)$ (nét đứt). (a) $n = 10$. (b) $n = 100$. (c) $n = 1000$. Miền giá trị của $\theta$ trong mỗi khung hẹp hơn trong khung trước.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng một phân phối hậu nghiệm tập trung ở gần tham số đúng;
- chứng minh giới hạn chuẩn của phân phối hậu nghiệm, và kiểm tra các điều kiện của giới hạn này;
- nói được khoảng tin cậy Bayes nào là khoảng tin cậy trong giới hạn, và khi nào thì không;
- xấp xỉ một hệ số Bayes bằng phương pháp Laplace.

## Kiến thức cần có

Chương 1: @def:smod-exponential, @thm:smod-cumulants. Chương 2: @eq:dcsn-posterior. Chương 5: @def:mzes-classical, @thm:mzes-asymptotic-normal, @cor:mzes-mle, @thm:mzes-wald, @prop:mzes-roots, @prop:mzes-sandwich-consistent. Chương 10: @eq:cgla-dqm, @eq:cgla-new-mass, @prop:cgla-dqm-score, @prop:cgla-dqm-sufficient, @thm:cgla-lan, @eq:cgla-delta, @eq:cgla-lan, @cor:cgla-linear. P1: @thm:hoeffding, @thm:borel-cantelli-first. P2: @thm:conj-beta-binomial, @thm:conj-normal-normal, @pit:conj-zero-prior, @prop:conj-concentration, @prop:conj-jeffreys-invariant, @def:conj-bayes-factor, @ex:conj-lindley, @sec:conj-large-samples. P3: @eq:pexp-total-variation, @prop:pexp-scheffe, @prop:slaw-iid-truncation, @thm:wconv-slutsky, @thm:lind-multivariate, @def:ldev-relative-entropy. N6: @thm:mct-fatou, @thm:mct-dominated, @thm:fub-tonelli.

Chữ $\pi$ là tiên nghiệm và mật độ của tiên nghiệm, còn trong một hằng số như $2\pi$ nó là số pi. Ký hiệu $P_n f$ là trung bình của $f(X_1), \ldots, f(X_n)$, và $G_n f = \sqrt n \, (P_n f - P f)$. Chữ $h$ là tham số địa phương. Các chương trình nằm trong `examples/P7/posterior/`.
