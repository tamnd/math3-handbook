---
title: "Tóm tắt"
source: content/D4-probabilistic-method/12-thresholds/summary.md
source_hash: "f1a45a31"
translator: agent
reviewed_by: ""
---

- Với một họ tăng không tầm thường $\mathcal{F}$, xác suất $\mu_p(\mathcal{F})$ tăng từ $0$ đến $1$, và xác suất tới hạn $p_c(\mathcal{F})$ là số $p$ có $\mu_p(\mathcal{F}) = 1/2$.
- Một phủ có một phần tử nằm trong mỗi phần tử tối tiểu, và chi phí của nó tại $p$ là $\sum_T p^{|T|}$. Ngưỡng kỳ vọng $q(\mathcal{F})$ là số $p$ lớn nhất có một phủ với chi phí nhiều nhất là $1/2$, và $q(\mathcal{F}) \le p_c(\mathcal{F})$.
- Các hàng của một lưới $n \times n$ có $q < 1/n$ và $p_c$ cỡ $(\ln n)/n$, nên có thể cần một thừa số $\ln \ell$.
- Các phủ yếu cho $q(\mathcal{F}) \le q_f(\mathcal{F}) \le p_c(\mathcal{F})$, và một độ đo $\tau$-trải trên các phần tử tối tiểu cho $q_f(\mathcal{F}) \le \tau$.
- Định lý Park-Pham: $p_c(\mathcal{F}) \le 16 \, q(\mathcal{F}) \big( \lfloor \log_2 \ell(\mathcal{F}) \rfloor + 1 \big)$. Nếu một tập ngẫu nhiên dựng qua các vòng không thuộc $\mathcal{F}$, các mảnh lớn của nó tạo thành một phủ, và phủ này trung bình là rẻ.
- Các độ đo trải cho các ngưỡng $O(\log n / n)$ với chu trình Hamilton và cây khung có bậc bị chặn, và $O(\log n / n^{k-1})$ với cặp ghép hoàn hảo của siêu đồ thị $k$-đều.
- Một họ gồm nhiều hơn $w! \, (r - 1)^w$ tập kích thước $w$ chứa một hoa hướng dương có $r$ cánh hoa. Các họ trải cho cận $(C r^3 \ln w \ln \ln w)^w$ của Alweiss, Lovett, Wu và Zhang.
- Hằng số tốt nhất trong định lý vẫn còn mở. Hai bản tiền ấn phẩm năm 2026, chưa được bình duyệt, công bố các chứng minh cho giả thuyết $q_f \le K' q$ của Talagrand và cho giả thuyết hoa hướng dương.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p_c(\mathcal{F})$ | xác suất tới hạn của một họ tăng $\mathcal{F}$, số $p$ có $\mu_p(\mathcal{F}) = 1/2$ | @sec:kkc-opening |
| $\ell(\mathcal{F})$ | kích thước lớn nhất của một phần tử tối tiểu của một họ tăng $\mathcal{F}$ | @sec:kkc-opening |
| $q(\mathcal{F})$ | ngưỡng kỳ vọng của một họ tăng $\mathcal{F}$, số $p$ lớn nhất mà tại đó $\mathcal{F}$ là $p$-nhỏ | @sec:kkc-expectation |
| $q_f(\mathcal{F})$ | ngưỡng kỳ vọng phân số của một họ tăng $\mathcal{F}$ | @sec:kkc-conjecture |
