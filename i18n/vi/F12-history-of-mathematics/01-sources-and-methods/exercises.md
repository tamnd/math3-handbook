---
title: "Bài tập"
source: content/F12-history-of-mathematics/01-sources-and-methods/exercises.md
source_hash: "fd21eddc"
translator: agent
reviewed_by: ""
---

Các Bài tập 1 đến 5 dùng các công thức của @sec:srcm-dating với các con số, và các Bài tập 6 đến 8 chứng minh các sự kiện về trung bình có trọng số theo những cách mới. Các Bài tập 9 đến 14 dùng dữ liệu thật, và Bài tập 15 kiểm tra một truyền thuyết.

::: exercise exr:srcm-age-075 {level=1}
Một mẫu vật giữ lại 75 phần trăm hoạt độ hiện đại, nên $F = 0.75$. Tìm tuổi cacbon phóng xạ quy ước của nó, làm tròn tới năm gần nhất, với $\tau = 8032.93$.
:::

::: exercise exr:srcm-mean-life {level=1}
Chứng minh rằng $\tau = 5568/\ln 2$ bằng 8033 khi làm tròn tới năm gần nhất. Sau đó chứng minh rằng sau $\tau$ năm phần còn lại là $1/e$, và rằng @eq:srcm-age cho tuổi 5568 với $F = 1/2$.
:::

::: exercise exr:srcm-two-dates {level=1}
Hai niên đại của một hiện vật là $1000 \pm 20$ và $1100 \pm 40$. Tìm các trọng số, trung bình có trọng số $\bar{t}$ và độ lệch chuẩn $1/\sqrt{W}$ của nó.
:::

::: exercise exr:srcm-two-dates-t {level=1}
Với hai niên đại của @exr:srcm-two-dates, tính $T$ từ @eq:srcm-test. Hai niên đại có qua được phép kiểm định ở mức ý nghĩa 5 phần trăm, với một bậc tự do, không?
:::

::: exercise exr:srcm-two-formula {level=1}
Chứng minh rằng với hai niên đại $T = (t_1 - t_2)^2/(\sigma_1^2 + \sigma_2^2)$. Kiểm tra công thức với các con số của @exr:srcm-two-dates-t.
:::

::: exercise exr:srcm-least-squares {level=2}
Đặt $S(\theta) = \sum w_i (t_i - \theta)^2$ với một số thực $\theta$. Chứng minh rằng $S(\theta) = T + W (\bar{t} - \theta)^2$. Suy ra rằng $\bar{t}$ là số duy nhất làm $S$ nhỏ nhất, và rằng giá trị nhỏ nhất của $S$ là $T$.
:::

::: exercise exr:srcm-cauchy-schwarz {level=2}
Chứng minh phần 1 của @prop:srcm-weighted-mean theo một cách thứ hai. Áp dụng @thm:cauchy-schwarz cho các vectơ $(c_1 \sigma_1, \dots, c_k \sigma_k)$ và $(1/\sigma_1, \dots, 1/\sigma_k)$ của $\mathbb{R}^k$, và chứng minh rằng $\sum c_i^2 \sigma_i^2 \ge 1/W$ khi $\sum c_i = 1$. Tìm khi nào dấu bằng xảy ra.
:::

::: exercise exr:srcm-two-forms {level=2}
Phần 3 của @prop:srcm-weighted-mean cho một dạng thứ hai của $T$.

1. Tính $T$ cho các niên đại của @exr:srcm-two-dates theo cả hai dạng.
2. Chứng minh rằng $T$ không thay đổi khi bạn cộng cùng một số $c$ vào mọi $t_i$.
3. Một máy tính giữ khoảng 16 chữ số thập phân có nghĩa. Trong dạng thứ hai, hai số hạng cho các tuổi Bakhshali gần $1.1 \times 10^{4}$ và hiệu của chúng gần 11. Bạn có thể trông đợi bao nhiêu chữ số có nghĩa của $T$, và vì sao phần 2 giúp ích cho một chương trình?
:::

::: exercise exr:srcm-age-error {level=2}
Trong @ex:srcm-age-087 phòng thí nghiệm đo được $F = 0.87$. Tìm độ lệch chuẩn của tuổi với $\sigma_F = 0.0025$. Giá trị $\sigma_F$ nào cho sai số 10 năm?
:::

::: exercise exr:srcm-copies {level=2}
Đây là một mô hình của việc sao chép. Mỗi lần một người chép chép một bảng, mỗi con số vẫn đúng với xác suất $0.99$, và các lần chép là độc lập.

1. Tìm xác suất để một con số vẫn đúng sau 10 lần chép.
2. Một bảng có 60 con số. Bạn trông đợi bao nhiêu con số trong đó bị sai sau 10 lần chép?
3. Hai bản sao bắt nguồn từ bản gốc qua hai chuỗi riêng biệt gồm 10 lần chép. Tìm xác suất để cả hai đều thay đổi một con số cho trước.
4. Nêu hai sự kiện về những người chép thật mà mô hình này bỏ qua.
:::

::: exercise exr:srcm-row-nine {level=2}
Hàng 9 của Plimpton 322 có 9 01 ở cột II và 12 49 ở cột III. Trong Bảng 6 của Robson, số của nó là $x = 2;05$ [@robson2001, p. 186].

1. Viết 9 01, 8 01 và 12 49 trong cơ số 10.
2. Chứng minh rằng $12\,49^2 - 8\,01^2$ là bình phương của $10\,00$, và $12\,49^2 - 9\,01^2$ không phải là một số chính phương.
3. Viết $x$ dưới dạng một phân số tối giản $p/q$ và tính bộ ba $(p^2 - q^2, \, 2pq, \, p^2 + q^2)$.
4. Quy tắc ủng hộ cách đọc nào trong hai cách đọc của cột II?
:::

::: exercise exr:srcm-recompute {level=2}
Tính toán. Chạy `go test -v` trong examples/F12/sources và đọc bảy dòng của TestSevenErrors.

1. So sánh bảy dòng đó với bảng của @sec:srcm-recompute.
2. Giả sử một bản sao có 1 06 thay cho 1 05 ở cột II của hàng 5, trong đó $x = 2;15$. Hãy dự đoán dòng mà `Recompute` in ra, và kiểm tra dự đoán của bạn.
3. Ở hàng 15, với $x = 1;48$, tính các bội của bộ ba ở các cột II và III. Giải thích vì sao chương trình in ra “II or III” cho hàng này và không thể quyết định.
:::

::: exercise exr:srcm-likelihood {level=3}
Giả sử $t_1, \dots, t_k$ độc lập và có phân phối chuẩn, với trung bình chung $\theta$ và các độ lệch chuẩn $\sigma_i$. Mật độ của $t_i$ là
$$ f_i(x) = \frac{1}{\sigma_i \sqrt{2\pi}} \exp\left( -\frac{(x - \theta)^2}{2 \sigma_i^2} \right) . $$
*Hàm hợp lý* $L(\theta)$ là tích $\prod f_i(t_i)$, được xem như một hàm của $\theta$. Với $S$ như trong @exr:srcm-least-squares, chứng minh rằng $-2 \ln L(\theta) = C + S(\theta)$ với một số $C$ không phụ thuộc vào $\theta$. Suy ra rằng $L$ lớn nhất tại $\theta = \bar{t}$, và rằng
$$ 2 \ln \frac{L(\bar{t})}{L(\theta)} = W (\bar{t} - \theta)^2 . $$
Sau đó giải thích trong một hoặc hai câu rằng thống kê $T$ là phần nào của $-2 \ln L$.
:::

::: exercise exr:srcm-bakhshali-t {level=3}
Tính toán. Báo cáo về Bakhshali cho $T = 11.416$ với năm tờ, và @ex:srcm-bakhshali-five cho $T = 11.45$.

1. Tính lại $\bar{t}$, $1/\sqrt{W}$ và $T$ từ năm tuổi đã công bố bằng một chương trình, tới bốn chữ số thập phân.
2. Chứng minh rằng $\partial T / \partial t_j = 2 w_j (t_j - \bar{t})$.
3. Mỗi tuổi đã công bố được làm tròn tới một số nguyên năm. Dùng phần 2 để ước lượng việc làm tròn này có thể thay đổi $T$ bao nhiêu, và so sánh với $11.447 - 11.416$.
4. Sự khác biệt đó có thay đổi kết luận của phép kiểm định không?
:::

::: exercise exr:srcm-open-legend {level=4}
Mở. Chọn một câu chuyện về một nhà toán học mà bạn đã nghe hơn một lần. Tìm nguồn cổ nhất của câu chuyện mà bạn có thể mở, và nguồn cổ nhất mà bất kỳ tác giả nào nêu tên. Tính khoảng cách tính bằng năm từ sự kiện tới mỗi nguồn. Viết một đoạn văn theo hình thức của @sec:srcm-legends: câu chuyện, nguồn, khoảng cách, những chữ cho thấy lời đồn, và kết luận của bạn.
:::

## Cùng trao đổi

1. Một truyền thuyết có thể dạy một điều đúng về toán học ngay cả khi sự kiện đã không xảy ra. Một cuốn sách lịch sử có nên kể truyền thuyết không, và nếu có thì kể như thế nào?
2. Một niên đại cacbon phóng xạ cho tuổi của vỏ cây. Một ấn bản phê bình cho văn bản của một bản gốc đã mất, và một phát biểu lại cho nội dung của nó bằng các ký hiệu của chúng ta. Trong ba thứ đó, thứ nào gần nhất với một sự kiện, và thứ nào gần nhất với một cách diễn giải?
3. Robson đọc Plimpton 322 như danh sách bài toán của một thầy giáo, và tiêu đề bài báo của Mansfield và Wildberger gọi nó là lượng giác. Bằng chứng mới nào sẽ giải quyết câu hỏi này, và bằng chứng như thế có thể tồn tại không?
