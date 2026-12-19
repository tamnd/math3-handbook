---
title: Hỗn loạn, entropy tô pô và số mũ Lyapunov
source: content/N10-dynamical-systems/10-chaos/index.md
source_hash: "bbbebc9c"
translator: agent
reviewed_by: ""
---

Năm 1963 Lorenz chạy một mô hình đối lưu trên một máy tính nhỏ và cho nó chạy lại từ các số được in ra với ba chữ số. Lần chạy mới đi theo lần chạy cũ một lúc, rồi đi theo đường riêng của nó. @fig:chao-opening lặp lại thí nghiệm này với hệ Lorenz của N4 (@eq:dep-lorenz). Hai nghiệm bắt đầu cách nhau $10^{-8}$. Chúng đi cùng nhau tới $t = 20$, và sau $t = 33$ chúng dao động độc lập với nhau. Tuy vậy cả hai vẫn ở trên cùng một tập bị chặn, và cả hai dao động giữa cùng hai thùy theo cùng một kiểu bất thường.

::: figure fig:chao-opening {fig=n10-chao-opening panels=1 width=1.0}
Tọa độ $x(t)$ của hai nghiệm của hệ Lorenz với $\sigma = 10$, $\rho = 28$ và $\beta = \frac83$, từ $(1, 1, 1)$ (nét liền) và từ $(1 + 10^{-8}, 1, 1)$ (nét đứt), với $0 \le t \le 40$, tính bằng phương pháp Runge-Kutta với bước $0.005$. Tới $t = 20$ chúng khác nhau ít hơn $10^{-4}$. Đường thẳng đứng đánh dấu $t = 32.5$, nơi lần đầu tiên chúng khác nhau nhiều hơn $1$.
:::

Chương này biến quan sát đó thành toán học. Các Chương 7 và 8 đã gặp các ánh xạ có điểm tuần hoàn với mọi chu kỳ, có quỹ đạo trù mật và có các quỹ đạo tách xa nhau. Ở đây các tính chất này trở thành một định nghĩa của hỗn loạn, và hai con số đo xem một ánh xạ có bao nhiêu hỗn loạn. Số các quỹ đạo $n$ bước có thể phân biệt được ở một độ phân giải cố định tăng như $e^{nh}$, và $h$ là entropy tô pô. Số mũ Lyapunov đo tốc độ các quỹ đạo gần nhau tách xa nhau, và nó là tốc độ trong @fig:chao-opening. Cả hai đều bằng $\log 2$ với ánh xạ lều, và cả hai được tính ở đây cho họ logistic. Sau đó chương chuyển sang các tập mà trên đó các quỹ đạo hỗn loạn sống: các tập thu hút, các tập hút Lorenz và Hénon, và các số chiều phân số của chúng. Bổ đề bám đuổi trả lời một mối lo mà hình mở đầu gợi ra. Nếu mọi sai số đều tăng, tại sao lại tin một quỹ đạo tính bằng máy?

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định nghĩa hỗn loạn của Devaney, chứng minh rằng tính bắc cầu và các điểm tuần hoàn trù mật cho sự phụ thuộc nhạy cảm, và kiểm tra định nghĩa cho phép dịch, ánh xạ lều và ánh xạ con mèo;
- định nghĩa entropy tô pô bằng các tập tách và các tập phủ, chứng minh rằng phép liên hợp giữ nguyên nó, và tính nó cho các phép quay và các dịch con kiểu hữu hạn;
- đếm các khúc của các bước lặp của một ánh xạ trên khoảng, và ước lượng entropy của nó từ các số đó;
- định nghĩa và tính các số mũ Lyapunov của các ánh xạ và các dòng, bằng tích các ma trận và các bước QR;
- tìm các tập thu hút từ các miền bẫy, và mô tả các tập hút Lorenz và Hénon;
- chứng minh bổ đề bám đuổi cho ánh xạ con mèo, và nói nó có nghĩa gì với các quỹ đạo tính bằng máy;
- tính các số chiều đếm hộp và số chiều của Kaplan và Yorke.

## Kiến thức cần có

Từ Chương 1 bạn cần phép liên hợp và phép nửa liên hợp (@def:orb-conjugacy, @thm:orb-conjugacy-keeps), ánh xạ nhân đôi và ánh xạ lều cùng với phép liên hợp của nó với ánh xạ logistic (@prop:orb-tent-logistic), các phép quay (@thm:orb-irrational-rotation) và đạo hàm dọc theo một chu trình (@prop:orb-cycle-derivative). Từ Chương 4 bạn cần ánh xạ con mèo và tính giãn cách của nó (@def:sst-cat-map, @prop:sst-expansive). Chương 7 cho họ logistic và các dãy nhào trộn (@def:logi-logistic-map, @def:logi-kneading), và Chương 8 cho phép dịch và các dịch con kiểu hữu hạn (@thm:symb-shift, @thm:symb-growth). Từ N4 bạn cần sự phụ thuộc nhạy cảm (@def:dep-sensitive), hệ Lorenz (@prop:dep-lorenz-bounded) và các miền bẫy (@def:pbt-trapping), và từ N3 tập Cantor (@def:cpt-cantor-set) và các hệ hàm lặp (@thm:cmap-hutchinson).
