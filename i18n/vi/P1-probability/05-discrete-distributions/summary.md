---
title: Tóm tắt
source: content/P1-probability/05-discrete-distributions/summary.md
source_hash: "8c66fe46"
translator: agent
reviewed_by: ""
---

- Một biến Bernoulli nhận giá trị 1 với xác suất $p$ và 0 trong trường hợp còn lại. Số lần thành công trong $n$ phép thử độc lập có phân phối $\operatorname{Bin}(n, p)$, với kỳ vọng $np$ và phương sai $np(1-p)$ (@def:binomial, @thm:binomial-mean-variance). Các xác suất nhị thức tăng đến $\lfloor (n+1)p \rfloor$ rồi giảm (@prop:dl-binomial-mode).
- Số thứ tự $T$ của phép thử có lần thành công đầu tiên có phân phối $\operatorname{Geom}(p)$, với $\mathbb{P}(T > n) = (1-p)^n$, kỳ vọng $1/p$ và phương sai $(1-p)/p^2$ (@def:geometric, @prop:dl-geometric-mean-variance). Nó không nhớ, và đó là phân phối không nhớ duy nhất trên $\{1, 2, \ldots\}$ (@thm:geometric-memoryless, @exr:dl-memoryless-characterization).
- Số thứ tự của phép thử có lần thành công thứ $r$ có phân phối $\operatorname{NegBin}(r, p)$, là tổng của $r$ khoảng chờ hình học độc lập, với kỳ vọng $r/p$ (@def:negative-binomial, @prop:dl-negative-binomial-sum).
- Các lần rút không hoàn lại cho phân phối $\operatorname{Hyp}(N, K, n)$. Kỳ vọng của nó là $np$ với $p = K/N$, như khi rút có hoàn lại, và phương sai của nó nhỏ hơn theo thừa số $\frac{N-n}{N-1}$ (@def:hypergeometric, @prop:dl-hypergeometric-mean-variance). Với một cái bình lớn, nó gần với phân phối nhị thức (@prop:hypergeometric-binomial-limit).
- $\operatorname{Poisson}(\lambda)$ có $\mathbb{P}(X = k) = e^{-\lambda} \lambda^k / k!$, và kỳ vọng lẫn phương sai của nó đều bằng $\lambda$ (@def:poisson, @thm:poisson-mean-variance).
- Luật biến cố hiếm: nếu $np_n \to \lambda$ thì $\operatorname{Bin}(n, p_n)$ tiến tới $\operatorname{Poisson}(\lambda)$ (@thm:poisson-limit). Các thời điểm ngẫu nhiên trên trục thời gian cho các số đếm Poisson trên các khoảng và các thời gian chờ có đuôi $e^{-\lambda t}$ (@prop:dl-slots-limit).
- Một phân phối Poisson khớp với số liệu ngựa đá của Bortkiewicz: kỳ vọng 0.61 và phương sai 0.608 gần bằng nhau, và các số đếm dự đoán gần với các số đếm quan sát được (@sec:dl-rare-events).
- Bảng ở @sec:dl-table tập hợp sáu phân phối, và @fig:dl-law-table cho thấy chúng liên hệ với nhau qua phép lấy tổng, các trường hợp riêng và các giới hạn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Ber}(p)$ | phân phối Bernoulli với xác suất thành công $p$ | @sec:dl-binomial |
| $\operatorname{Bin}(n, p)$ | phân phối nhị thức của số lần thành công trong $n$ phép thử độc lập | @sec:dl-binomial |
| $\operatorname{Geom}(p)$ | phân phối hình học của số thứ tự phép thử có lần thành công đầu tiên | @sec:dl-geometric |
| $\operatorname{NegBin}(r, p)$ | phân phối nhị thức âm của số thứ tự phép thử có lần thành công thứ $r$ | @sec:dl-geometric |
| $\operatorname{Hyp}(N, K, n)$ | phân phối siêu bội của số quả đỏ trong $n$ lần rút không hoàn lại | @sec:dl-hypergeometric |
| $\operatorname{Poisson}(\lambda)$ | phân phối Poisson với kỳ vọng $\lambda$ | @sec:dl-poisson |
