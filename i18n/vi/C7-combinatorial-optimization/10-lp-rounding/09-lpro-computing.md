---
title: "Tính toán"
source: content/C7-combinatorial-optimization/10-lp-rounding/09-lpro-computing.md
source_hash: "e9503d40"
translator: agent
reviewed_by: ""
---

Một định lý nói về trường hợp xấu nhất. Vào một ngày bình thường thì điều gì xảy ra? Mỗi thuật toán của chương này đưa ra một cận cho chính lần chạy của nó, nên ta đo được điều này mà không cần biết giá trị tối ưu.

## Một rừng kèm chứng minh

Hàm `SteinerForest` trả về các cạnh đã mua, các cạnh được giữ và mọi hào, bằng phân số chính xác. Muốn kiểm tra kết quả, ta không cần tin chương trình. Hãy kiểm tra rằng các cạnh được giữ nối mọi cặp, cộng các hào vượt qua mỗi cạnh và so sánh với chi phí của cạnh đó, rồi chia chi phí của rừng cho tổng của mọi hào.

Chúng tôi lấy $n$ điểm ngẫu nhiên trong một hình vuông, mọi cặp điểm làm các cạnh, và $\frac n4$ cặp ngẫu nhiên phải được nối. Vậy có $k = \frac n2$ đỉnh bắt buộc. Bảng cho chi phí chia cho giá trị đối ngẫu, với 20 thể hiện cho mỗi kích thước.

| $n$ | $k$ | $2 - \frac2k$ | Mọi cạnh đã mua, trung bình | Các cạnh được giữ, trung bình | Các cạnh được giữ, lớn nhất |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 4 | 1.500 | 1.672 | 1.268 | 1.449 |
| 16 | 8 | 1.750 | 2.167 | 1.566 | 1.680 |
| 32 | 16 | 1.875 | 2.454 | 1.755 | 1.819 |
| 64 | 32 | 1.938 | 2.814 | 1.858 | 1.895 |

Bước cuối là quan trọng: không có nó, thương vượt quá 2. Có nó, thương vẫn gần cận của định lý. Điều này không có nghĩa là các rừng đó tồi: thương này so sánh với giá trị đối ngẫu chứ không so sánh với giá trị tối ưu.

Với bài toán phủ tập hợp, chúng tôi lấy các họ gồm $2n$ tập ngẫu nhiên trên $n$ phần tử. Mỗi phần tử nằm trong một tập với xác suất $\frac14$, các chi phí từ 1 đến 10, và mỗi phần tử còn có một tập riêng của nó với chi phí 10. Các số là trung bình trên 30 họ.

| $n$ | Tham lam chia cho $L$ | Làm tròn chia cho $L$ |
| ---: | ---: | ---: |
| 5 | 1.065 | 1.000 |
| 10 | 1.100 | 1.029 |
| 20 | 1.160 | 1.682 |

Với các họ nhỏ, bài toán quy hoạch thường có một nghiệm nguyên, và khi đó phép làm tròn là hoàn hảo. Với các họ lớn hơn, $f$ tăng, và số tập vượt qua ngưỡng $\frac1f$ tăng theo. Tính trung bình, thuật toán tham lam vẫn cách cận không quá 16 phần trăm, thấp hơn $H_k$ rất nhiều.

## Các tỉ số tốt nhất đã biết

Có thể đi xa đến đâu? Với mỗi bài toán có hai câu hỏi: tỉ số tốt nhất của một thuật toán đa thức, và một giới hạn mà dưới một giả thiết nào đó, không thuật toán đa thức nào xuống thấp hơn được. Bảng chỉ có các kết quả đã qua bình duyệt. Chúng tôi bỏ qua những cải thiện tiến về 0 với các thể hiện lớn.

| Bài toán | Tỉ số | Giới hạn | Giả thiết |
| --- | --- | --- | --- |
| Phủ đỉnh | 2 (@thm:lpro-half-integral) | $\sqrt2 - \varepsilon$ [@khotminzersafra2023] | P $\neq$ NP |
| Phủ tập hợp, $n$ phần tử | $H_k$ (@thm:lpro-greedy-set-cover) | $(1 - \varepsilon) \ln n$ [@dinursteurer2014] | P $\neq$ NP |
| Mệnh đề tuyển có 3 literal | $\frac78$ (@exr:lpro-three-literals) | $\frac78 + \varepsilon$ [@hastad2001] | P $\neq$ NP |
| Cây Steiner | $\ln 4 + \varepsilon < 1.39$ [@byrka2013] | $\frac{96}{95}$ [@chlebikchlebikova2008] | P $\neq$ NP |
| Rừng Steiner | $2 - 10^{-11}$ [@ahmadi2025] | như với cây | P $\neq$ NP |
| Đặt cơ sở phục vụ, mêtric | 1.488 [@li2013] | 1.463 [@guhakhuller1999] | mạnh hơn P $\neq$ NP |
| Việc trên các máy | 2 (@thm:lpro-scheduling) | $\frac32$ [@lenstrashmoystardos1990] | P $\neq$ NP |

Giới hạn $\frac78 + \varepsilon$ là cho các mệnh đề tuyển có đúng ba literal. Ở đó tỉ số lớn hơn là tốt hơn, và không thuật toán đa thức nào đạt được giới hạn này. Trong bảng, $\varepsilon$ là một số dương bất kỳ. Với phủ đỉnh, giới hạn trước đó là 1.36 [@dinursafra2005]. Dưới giả thuyết trò chơi duy nhất, bài toán này không có tỉ số $2 - \varepsilon$ [@khotregev2008]. Với bài toán đặt cơ sở phục vụ, giả thiết là không phải mọi bài toán trong NP đều giải được trong $n^{O(\log \log n)}$ bước. Tập D14 giải thích các giới hạn như vậy.

Ba tuyên bố có từ những tuần cuối trước khi chương này được viết. Chúng tôi xem lại chúng vào ngày 27 tháng 12 năm 2026. Khi đó chúng là các bản thảo chưa qua bình duyệt, và không điều gì trong chương này dùng đến chúng. Một bài viết ngày 14 tháng 12 năm 2026 tuyên bố một tỉ số thấp hơn $\ln 4$ một chút cho cây Steiner [@hajiaghayi2026]. Một bài khác, ngày 17 tháng 12, tuyên bố 1.288 cho cùng bài toán này [@lizeng2026]. Một bài viết ngày 25 tháng 11 tuyên bố một tỉ số cho bài toán đặt cơ sở phục vụ, xuống đến giới hạn 1.463 của bảng [@hajiaghayimahdian2026].

::: check chk:lpro-computing
1. Trong bảng thứ nhất, vì sao trung bình của mọi cạnh đã mua có thể lớn hơn $2 - \frac2k$ mà không mâu thuẫn với định lý?
2. Một lần chạy trả về một rừng có chi phí 540 và các hào có tổng 300. Bạn biết gì về giá trị tối ưu?
3. Vì sao hàng của rừng Steiner có giới hạn ít nhất bằng giới hạn của cây Steiner?
:::
