---
title: Tóm tắt
source: content/P2-statistics/09-bootstrap/summary.md
source_hash: "71f0d25e"
translator: agent
reviewed_by: ""
---

- Một phiếm hàm thống kê ánh xạ một phân phối $F$ thành một số (@def:boot-functional). Nguyên lý thế vào ước lượng $T(F)$ bằng $T(F_n)$, cùng phiếm hàm ấy của hàm phân phối thực nghiệm (@def:boot-plug-in). Phương sai thế vào có độ chệch $-\frac{\sigma^2}{n}$ (@prop:boot-plug-in-variance).
- Bootstrap thay $F$ bằng $F_n$ trong phân phối mẫu của một thống kê. Một mẫu bootstrap là $n$ lần rút có hoàn lại từ dữ liệu, và phân phối bootstrap là phân phối của $\hat\theta^*$ khi biết dữ liệu (@def:boot-bootstrap-law). Có $\binom{2n-1}{n}$ mẫu lấy lại phân biệt (@thm:boot-distinct-resamples).
- $B$ mẫu lấy lại xấp xỉ phân phối bootstrap. Câu trả lời mang một sai số thống kê, do $F_n \ne F$, và một sai số Monte Carlo, giảm như $\frac{1}{\sqrt B}$ (@prop:boot-mc-error).
- Sai số chuẩn bootstrap là độ lệch chuẩn của các bản lặp (@def:boot-standard-error). Nó dùng được cho trung vị và hệ số tương quan (@ex:boot-sleep-median, @ex:boot-correlation). Khoảng 200 mẫu lấy lại là đủ cho nó, và từ 1000 đến 2000 cho một khoảng tin cậy.
- Khoảng phân vị đọc các phân vị của các bản lặp (@def:boot-percentile, @alg:boot-percentile). Khoảng cơ bản lấy đối xứng chúng qua $\hat\theta$, và khoảng bootstrap-t bootstrap một sai số chuẩn hóa Student (@def:boot-bootstrap-t, @alg:boot-t). Khoảng phân vị tôn trọng các ánh xạ đơn điệu (@prop:boot-percentile-invariance). Tất cả đều có thể thất bại với mẫu nhỏ (@pit:boot-small-n).
- Bootstrap của trung bình là vững: phân phối của nó tiến tới phân phối mẫu thật, một cách đều (@thm:boot-mean-consistent). Với giá trị lớn nhất của một mẫu đều, nó thất bại với mọi $n$, vì mẫu lấy lại giữ giá trị lớn nhất với xác suất gần 0.632 (@thm:boot-max-fails).
- Bootstrap tham số rút từ một mô hình đã khớp (@def:boot-parametric). Nó thừa hưởng mọi giả thiết của mô hình (@pit:boot-parametric-model).
- Phương pháp jackknife dùng $n$ ước lượng bỏ một (@def:boot-jackknife, @alg:boot-jackknife). Nó khử một độ chệch bậc $\frac1n$ (@thm:boot-jackknife-bias), cho $\frac{s^2}{n}$ với trung bình (@prop:boot-jackknife-mean), và thất bại với trung vị (@prop:boot-jackknife-median).
- Một kiểm định bootstrap lấy mẫu lại từ một phân phối thỏa mãn giả thuyết (@pit:boot-null-resampling). Với các bản lặp hoán đổi được, giá trị p Monte Carlo $\frac{1 + \#\{b : T_b^* \ge t\}}{B + 1}$ cho một kiểm định có mức chính xác (@prop:boot-test-level).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P^{*}$ | xác suất khi lấy mẫu lại từ dữ liệu, khi biết dữ liệu; $E^{*}$ và $\operatorname{Var}^{*}$ là kỳ vọng và phương sai tương ứng | @sec:boot-idea |
| $\hat{\theta}^{*}$ | thống kê tính từ một mẫu bootstrap; $\hat\theta_b^*$ là bản lặp từ mẫu lấy lại $b$ | @sec:boot-idea |
| $\operatorname{se}_{\mathrm{boot}}$ | sai số chuẩn bootstrap lý tưởng, độ lệch chuẩn của phân phối bootstrap | @sec:boot-standard-error |
| $\hat{\theta}_{(i)}$ | ước lượng tính khi bỏ giá trị $x_i$; $\hat\theta_{(\cdot)}$ là trung bình của $n$ ước lượng bỏ một | @sec:boot-jackknife |
