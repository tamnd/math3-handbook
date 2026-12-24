---
title: Tóm tắt
source: content/P1-probability/07-joint-distributions/summary.md
source_hash: "316b15da"
translator: agent
reviewed_by: ""
---

- Một vectơ ngẫu nhiên $(X, Y)$ là một cặp biến ngẫu nhiên trên cùng một không gian xác suất. Phân phối đồng thời $\mu_{X,Y}$ của nó cho xác suất của mỗi tập Borel của mặt phẳng, và hàm phân phối đồng thời $F_{X,Y}(x, y) = \mathbb{P}(X \le x, Y \le y)$ xác định phân phối này (@def:random-vector, @def:joint-cdf, @thm:jd-joint-cdf-determines).
- Một cặp rời rạc có một hàm khối xác suất đồng thời $p_{X,Y}$, và một cặp liên tục có thể có một mật độ đồng thời $f_{X,Y}$. Các phân phối biên có được từ tổng theo một hàng hoặc tích phân theo một đường thẳng (@def:jd-joint-pmf, @def:joint-density, @prop:jd-marginal-pmf, @prop:jd-marginal-density). Các phân phối biên không xác định phân phối đồng thời (@pit:jd-marginals-not-enough).
- $X$ và $Y$ độc lập khi các biến cố $\{X \in A\}$ và $\{Y \in B\}$ độc lập; với một cặp có mật độ, điều này đúng khi và chỉ khi mật độ đồng thời là tích của các mật độ biên (@def:independent-random-variables, @thm:independence-product-density). Hàm của các biến độc lập là độc lập (@prop:jd-functions-independent).
- Phân phối của tổng các biến độc lập là tích chập của các phân phối của chúng (@prop:jd-convolution-pmf, @thm:convolution-density). Tổng của các biến Poisson độc lập có phân phối Poisson, và tổng của các biến chuẩn độc lập có phân phối chuẩn (@thm:jd-poisson-sum, @ex:jd-normal-sum).
- Với các biến độc lập, $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ (@thm:expectation-product-independent). Hiệp phương sai $\operatorname{Cov}(X, Y)$ đo sự biến thiên cùng nhau; phương sai của một tổng là tổng các hiệp phương sai, và với các biến không tương quan thì các phương sai cộng lại (@def:covariance, @thm:variance-of-sum). Điều này cho $\operatorname{Var} \operatorname{NegBin}(r, p) = r(1-p)/p^2$ (@ex:jd-negative-binomial-variance).
- Hệ số tương quan $\rho(X, Y)$ nằm trong $[-1, 1]$ theo bất đẳng thức Cauchy-Schwarz, và $|\rho| = 1$ khi và chỉ khi có một quan hệ tuyến tính (@def:correlation, @thm:cauchy-schwarz-expectation, @prop:correlation-bounds). Các biến không tương quan vẫn có thể phụ thuộc nhau (@fig:jd-zero-correlation-dependent).
- Một phép đổi biến trong mặt phẳng nhân mật độ với giá trị tuyệt đối của một định thức Jacobi. Ba mô hình dây cung ngẫu nhiên của Bertrand cho $\frac13$, $\frac12$ và $\frac14$, và mô phỏng khớp với từng mô hình (@sec:jd-change-of-variables).
- Phân phối chuẩn hai chiều có các phân phối biên chuẩn và hệ số tương quan $\rho$, và nó có được từ hai biến chuẩn độc lập qua một ánh xạ tuyến tính. Với phân phối này, các biến không tương quan thì độc lập (@def:bivariate-normal, @prop:jd-bivariate-normal, @thm:jd-bivariate-normal-independence). Các đường mức của nó là các elip (@fig:jd-bivariate-normal-contours).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $F_{X,Y}(x, y)$ | hàm phân phối đồng thời của cặp $(X, Y)$ | @sec:jd-random-vectors |
| $\mu_{X,Y}$ | phân phối đồng thời của cặp $(X, Y)$ | @sec:jd-random-vectors |
| $p_{X,Y}(x, y)$ | hàm khối xác suất đồng thời của một cặp rời rạc | @sec:jd-joint-densities |
| $f_{X,Y}(x, y)$ | mật độ đồng thời của một cặp | @sec:jd-joint-densities |
| $p * q$, $f * g$ | tích chập của hai hàm khối xác suất hoặc của hai mật độ | @sec:jd-sums |
| $\operatorname{Cov}(X, Y)$ | hiệp phương sai của $X$ và $Y$ | @sec:jd-covariance |
| $\rho(X, Y)$ | hệ số tương quan của $X$ và $Y$ | @sec:jd-covariance |
