---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/09-multiple-testing/summary.md
source_hash: "b31ec3ab"
translator: agent
reviewed_by: ""
---

- Nguyên lý kiểm định đóng biến các kiểm định cho mọi giao thành một quy tắc cho từng giả thuyết riêng lẻ, và quy tắc này kiểm soát tỉ lệ sai lầm theo họ (@thm:mltp-closed). Quy tắc Holm là bao đóng của kiểm định Bonferroni (@prop:mltp-holm).
- Kiểm định Simes có mức $\alpha$ khi các giá trị p độc lập (@thm:mltp-simes), còn trong các trường hợp khác, mức có thể lên tới $\alpha s_m$ (@prop:mltp-simes-worst). Quy tắc Hochberg cần bất đẳng thức của kiểm định này (@prop:mltp-hochberg).
- Tỉ lệ phát hiện sai kỳ vọng là tỉ phần trung bình của các kết quả sai. Khi các giá trị p đúng độc lập và có phân phối đều, quy tắc của Benjamini và Hochberg có tỉ lệ kỳ vọng đúng bằng $\frac{q m_0}{m}$ (@thm:mltp-bh). Quy tắc này giữ được cận đó dưới sự phụ thuộc hồi quy dương (@thm:mltp-prds). Với sự phụ thuộc bất kỳ, mức $\frac{q}{s_m}$ là đủ (@thm:mltp-by).
- Một ước lượng của $\frac{m_0}{m}$ cho nhiều kết quả hơn khi các giá trị p độc lập (@thm:mltp-storey), nhưng không an toàn trong các trường hợp khác.
- Tỉ lệ địa phương là xác suất để một kết quả là sai. Quy tắc đặt một ngưỡng cho tỉ lệ này tìm ra nhiều hiệu ứng nhất ứng với một tỉ lệ biên cho trước (@thm:mltp-local-fdr).
- Một hiệu ứng có độ lớn $\sqrt{2 r \ln m}$ tại một vị trí chưa biết có thể tìm ra được khi $r > 1$, và không tìm ra được khi $r < 1$ (@prop:mltp-max-test). Thống kê higher criticism phát hiện được một số lớn các hiệu ứng mà mỗi hiệu ứng yếu hơn thế.
- Sau một quy tắc chọn đơn giản, các khoảng có mức $1 - \frac{q R}{m}$ có tỉ lệ phủ sai không vượt quá $q$ (@thm:mltp-fcr).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I_0$, $m_0$ | tập các chỉ số của các giả thuyết đúng và số giả thuyết đúng | @sec:mltp-closed |
| $R$ | số giả thuyết bị bác bỏ | @sec:mltp-closed |
| $V$ | số giả thuyết đúng mà một quy tắc bác bỏ | @sec:mltp-closed |
| $p_{(k)}$ | giá trị p nhỏ thứ $k$ | @sec:mltp-simes |
| $s_m$ | $1 + \frac12 + \cdots + \frac1m$ | @sec:mltp-simes |
| $q$ | mức của một tỉ lệ | @sec:mltp-bh |
| $\hat\pi$ | ước lượng của tỉ phần các giả thuyết đúng | @sec:mltp-storey |
| $\ell(t)$, $Q(z)$ | tỉ lệ địa phương và tỉ lệ ở đuôi | @sec:mltp-two-groups |
| $\mathrm{HC}^*$ | thống kê higher criticism | @sec:mltp-sparse |
