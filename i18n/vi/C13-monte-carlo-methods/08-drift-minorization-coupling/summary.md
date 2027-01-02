---
title: "Tóm tắt"
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/summary.md
source_hash: "cfdbae0e"
translator: agent
reviewed_by: ""
---

- Một điều kiện trôi hình học $PV \le \gamma V + K$ làm cho xích quay về từ xa (@def:drmc-geometric-drift). Các lũy thừa $V^\theta$ cũng thỏa mãn điều kiện này (@prop:drmc-sqrt-drift).
- Nếu tập mức $\{V \le R\}$ với $R > 2K/(1 - \gamma)$ là nhỏ, thì $P$ là một phép co ngặt theo khoảng cách có trọng $\rho_\beta$ (@thm:drmc-harris-contraction). Vậy có một phân phối bất biến duy nhất (@prop:drmc-invariant-exists), và sự hội tụ là hình học (@cor:drmc-geometric, @cor:drmc-m-step).
- Một độ trôi về một tập nhỏ không cho một tốc độ, như một xích tuần hoàn cho thấy. Trên một tập đếm được, tính không tuần hoàn cho điều kiện chặn dưới của một lũy thừa của hạch (@prop:drmc-countable-geometric).
- Metropolis bước ngẫu nhiên với các bước bị chặn trên một phân phối mục tiêu có đuôi mũ là ergodic hình học với $V = e^{s|x|}$ (@thm:drmc-rwm-geometric). Một trọng số bị chặn làm cho bộ lấy mẫu độc lập ergodic đều (@prop:drmc-independence-uniform). Đuôi nặng loại trừ một tốc độ hình học.
- Nếu $|f| \le c(1 + V^\theta)$, thì phương trình Poisson $g - Pg = f - \pi(f)$ có nghiệm $g = \sum_n P^n \bar f$ (@prop:drmc-poisson-solution).
- Các hiệu martingale có trung bình các phương sai có điều kiện dần tới $\sigma^2$ và thỏa mãn điều kiện Lindeberg có điều kiện thì tuân theo định lý giới hạn trung tâm (@thm:drmc-martingale-clt).
- Với $|f| \le c(1 + V^{1/4})$ và $\mu(V) < \infty$, các trung bình theo xích tuân theo định lý giới hạn trung tâm với phương sai $\sigma^2_\infty(f) = \pi(g^2 - (Pg)^2)$ (@thm:drmc-chain-clt).
- Phương pháp trung bình theo lô ước lượng $\sigma^2_\infty(f)$ từ một lần chạy (@prop:drmc-batch-means, chỉ phát biểu). Các phép ghép cặp cho các cận tường minh cho $d_{TV}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V$, $\gamma$, $K$ | một hàm độ trôi và các hằng số của nó @eq:drmc-drift | @sec:drmc-drift |
| $b$ | hằng số của độ trôi $PV \le \lambda V + b\mathbf{1}_F$ | @sec:drmc-countable |
| $\lVert \varphi \rVert_\beta$ | chuẩn sup có trọng | @sec:drmc-drift |
| $\rho_\beta$ | khoảng cách biến phân toàn phần có trọng | @sec:drmc-drift |
| $\bar\alpha$ | hằng số co @eq:drmc-harris-constants | @sec:drmc-harris |
| $C_\pi$ | hằng số $2 + \beta\pi(V)$ của cận hình học | @sec:drmc-harris |
| $\bar f$ | hàm đã quy tâm $f - \pi(f)$ | @sec:drmc-poisson |
| $g$, $a$, $b$ | mật độ bước, tốc độ đuôi và cận của bước của Metropolis bước ngẫu nhiên | @sec:drmc-mh-geometric |
| $g$ | nghiệm của phương trình Poisson, trong các Mục 8.6 đến 8.8 | @sec:drmc-poisson |
| $v_k$ | phương sai có điều kiện của một hiệu martingale | @sec:drmc-martingale-clt |
| $\sigma^2_\infty(f)$ | phương sai tiệm cận của một trung bình theo xích | @sec:drmc-chain-clt |
| $\hat\sigma^2_{BM}$, $b$, $a$ | ước lượng trung bình theo lô, cỡ lô và số lô, trong Mục 8.9 | @sec:drmc-batch-means |
