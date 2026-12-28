---
title: "Các dung lượng symplectic và mêtric Hofer"
source: content/G16-symplectic-geometry/11-capacities-hofer/index.md
source_hash: "e652901d"
translator: agent
reviewed_by: ""
---

Chương 10 đã chứng minh rằng một hình cầu chỉ đặt vừa vào một hình trụ nếu bán kính của nó nhiều nhất là bằng bán kính của hình trụ. Chương này biến định lý đó thành một cách đo. Một dung lượng symplectic gán một kích thước cho mỗi tập con của $\mathbb{R}^{2n}$, và các ánh xạ symplectic không thể làm cho kích thước này lớn hơn. Với những kích thước như vậy ta chứng minh được các kết quả về những ánh xạ không trơn, và về những quỹ đạo mà ta không tính được.

@fig:hofr-limit cho thấy ứng dụng đầu tiên. Các ánh xạ $(q, p) \mapsto (q + \frac1k\sin kp, p)$ giữ nguyên diện tích, và chúng hội tụ đều đến ánh xạ đồng nhất. Các đạo hàm của chúng không hội tụ. Vậy từ một giới hạn đều ta không biết được gì về các đạo hàm, và ta không thể nhìn vào một công thức mà thấy được giới hạn đều của các ánh xạ symplectic có là symplectic hay không.

::: figure fig:hofr-limit {fig=g16-hofr-limit width=0.95}
Phép trượt $\varphi_k(q, p) = (q + \frac1k\sin kp, p)$ với $k = 12$. (a) Ảnh của mười một đường thẳng đứng. Mỗi ảnh luôn cách đường thẳng của nó một khoảng nhiều nhất là $\frac1{12}$. (b) Phần tử $\cos kp$ trong đạo hàm của $\varphi_k$, với $k = 4$, nét đứt, và với $k = 12$, nét liền. Nó nhận các giá trị $1$ và $-1$ với mọi $k$.
:::

Ba câu hỏi dẫn dắt ta. Mọi ánh xạ symplectic giữ nguyên những kích thước nào, và hai kích thước như vậy có thể khác nhau đến mức nào? Giới hạn đều của các vi phôi symplectic có là symplectic không, nếu nó là một vi phôi? Và một dòng Hamilton cần bao nhiêu năng lượng để dời một tập khỏi chính nó? Chương này trả lời từng câu hỏi, rồi cho thấy hai chỗ mà các câu trả lời chưa đầy đủ.

## Đường đi qua chương

@sec:hofr-opening nói một kích thước dành cho các ánh xạ symplectic phải làm được gì, và vì sao thể tích là chưa đủ. @sec:hofr-capacities định nghĩa các dung lượng, tìm dung lượng nhỏ nhất và dung lượng lớn nhất, và tính mọi dung lượng trên các ellipsoid. @sec:hofr-hofer-zehnder định nghĩa dung lượng của Hofer và Zehnder bằng các quỹ đạo đóng, với định lý của Chương 10 làm cận trên. @sec:hofr-orbits dùng dung lượng đó để tìm các quỹ đạo đóng trên nhiều mức của một hàm, và chứng minh giả thuyết Weinstein cho các siêu mặt kiểu tiếp xúc trong $\mathbb{R}^{2n}$.

@sec:hofr-rigidity chứng minh định lý của Eliashberg và Gromov: một vi phôi là giới hạn đều của các vi phôi symplectic thì là symplectic. @sec:hofr-norm định nghĩa độ dài của một đường các vi phôi Hamilton và chuẩn Hofer. @sec:hofr-energy chứng minh rằng với chuẩn này không hình cầu nào di chuyển được với giá rẻ, và do đó nó là một chuẩn. Đây là chứng minh dài nhất của chương.

@sec:hofr-staircase phát biểu kết quả về hình cầu nhỏ nhất chứa được một ellipsoid cho trước của $\mathbb{R}^4$. Câu trả lời là một cầu thang vô hạn, và mục này tính các bậc đầu tiên của nó. @sec:hofr-viterbo phát biểu giả thuyết của Viterbo về các vật thể lồi và phản ví dụ cho nó.

Nếu bạn chỉ muốn theo mạch chính, hãy đọc @sec:hofr-capacities, @sec:hofr-hofer-zehnder, @sec:hofr-rigidity, @sec:hofr-norm và @sec:hofr-energy. Hai mục cuối của chương không dùng chứng minh nào của các mục khác, chỉ dùng các định nghĩa.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa một dung lượng symplectic, và tính mọi dung lượng của một ellipsoid và của một đa đĩa;
- chứng minh rằng bề rộng Gromov và dung lượng trụ là dung lượng nhỏ nhất và dung lượng lớn nhất;
- chứng tỏ rằng một hàm có giá compact có một quỹ đạo đóng nhanh nếu giá trị lớn nhất của nó lớn hơn dung lượng của giá;
- tìm các quỹ đạo đóng trên một tập trù mật các mức gần một mức chính quy compact;
- chứng minh rằng một vi phôi là giới hạn đều của các ánh xạ symplectic thì là symplectic;
- tính các cận cho chuẩn Hofer và cho năng lượng dời một tập khỏi chính nó;
- với một ellipsoid của $\mathbb{R}^4$, xác định xem đã biết cận nào cho hình cầu nhỏ nhất của nó.

## Kiến thức cần có

Từ Chương 1 ta dùng định lý về các ánh xạ tuyến tính giữ nguyên bề rộng của các ellipsoid (@cor:slin-width-rigidity) và dạng chuẩn Williamson (@thm:slin-williamson). Từ Chương 2 ta dùng các bản đồ Darboux (@thm:darb-darboux). Từ Chương 3 ta dùng các dòng của hàm Hamilton và các quy tắc cho tích của chúng (@prop:hflw-group-rules). Từ Chương 8 ta dùng các siêu mặt kiểu tiếp xúc (@prop:cntc-contact-type). Từ Chương 10 ta dùng định lý không nén được (@thm:nsqz-gromov) và định lý về các quỹ đạo đóng (@thm:nsqz-periodic).

Từ các cuốn khác ta dùng các hàm bướu (@prop:pou-cutoff, @lem:pou-step), định lý của Weierstrass về các đa thức (@thm:weierstrass-approximation) và định lý mêtric hóa Urysohn (@thm:metz-urysohn).

Các dấu là các dấu của cả cuốn sách. Ta viết $z = q + ip$ và $\omega_0 = \sum_j dq_j \wedge dp_j$. Trường của một hàm $H$ được cho bởi $i_{X_H}\omega = dH$, vậy trong $\mathbb{R}^{2n}$ ta có $q' = \partial H/\partial p$, $p' = -\partial H/\partial q$ và $X_H = -i\nabla H$. Dòng của $\pi|z|^2$ là $e^{-2\pi it}z$. Các hình cầu $B^{2n}(r)$ và các hình trụ $Z(R) = \{ q_1^2 + p_1^2 < R^2 \}$ là mở, và ellipsoid $E(a_1, \dots, a_n)$ là tập mở của @eq:slin-ellipsoid.
