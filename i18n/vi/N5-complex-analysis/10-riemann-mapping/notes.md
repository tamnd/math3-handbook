---
title: Ghi chú
source: content/N5-complex-analysis/10-riemann-mapping/notes.md
source_hash: "731e9731"
translator: agent
reviewed_by: ""
---

## Lịch sử

Riemann phát biểu định lý ánh xạ trong luận án tiến sĩ năm 1851 của ông [@riemann1851]. Chứng minh của ông tìm ánh xạ từ nghiệm của một bài toán giá trị biên, và ông lấy sự tồn tại của nghiệm đó từ một nguyên lý cực tiểu cho tích phân Dirichlet. Weierstrass phản bác rằng một cực tiểu không nhất thiết đạt được, và trong năm mươi năm định lý chỉ được chứng minh cho các miền đặc biệt, chẳng hạn các miền có biên trơn hoặc biên đa giác.

William Fogg Osgood đưa ra chứng minh đầu tiên cho một miền đơn liên tùy ý vào năm 1900 [@osgood1900]. Ông dựng hàm Green của miền bằng cách vét cạn nó bởi các miền đa giác. Paul Koebe và Henri Poincaré chứng minh định lý đơn trị hóa vào năm 1907, định lý chứa định lý ánh xạ như một trường hợp riêng [@koebe1907]. Năm 1912 Koebe mô tả một phương pháp dựng ánh xạ bằng cách lặp lại các phép lấy căn bậc hai và các ánh xạ của đĩa [@koebe1912], chính là phép lặp của @alg:rmt-koebe.

Paul Montel chứng minh trong luận án năm 1907 của ông rằng một dãy hàm chỉnh hình bị chặn địa phương có một dãy con hội tụ đều địa phương [@montel1907]. Lipót Fejér và Frigyes Riesz nhận ra rằng tính compact này cho ngay ánh xạ như nghiệm của một bài toán cực trị. Tibor Radó công bố chứng minh của họ năm 1923 [@rado1923], và @sec:rmt-proof theo chứng minh đó, với ánh xạ căn bậc hai của Koebe cho bước cuối. Constantin Carathéodory chứng minh năm 1913 rằng ánh xạ của một miền Jordan thác triển thành một phép đồng phôi giữa các bao đóng [@caratheodory1913].

Koebe chứng minh rằng ảnh của một ánh xạ đơn diệp chuẩn hóa của đĩa chứa một đĩa tâm $0$ có bán kính cố định. Ludwig Bieberbach tìm ra bán kính tốt nhất $\frac14$ năm 1916, từ cận $|a_2| \le 2$ của @exr:rmt-quarter [@bieberbach1916]. Trong cùng bài báo đó ông hỏi liệu $|a_n| \le n$ với mọi $n$ hay không, với hàm Koebe là trường hợp cực biên. Louis de Branges chứng minh điều này năm 1985 [@debranges1985].

William Thurston đề xuất năm 1985 việc xấp xỉ ánh xạ Riemann bằng các ánh xạ giữa các cách xếp đường tròn. Burt Rodin và Dennis Sullivan chứng minh rằng phương pháp này hội tụ [@rodinsullivan1987]. Jeremy Gray kể lịch sử của định lý từ Riemann tới chứng minh của Fejér và Riesz [@gray1994].

## Đi tiếp từ đây

Chương 9 đã cho các ánh xạ tường minh giữa nhiều cặp miền; chương này chứng tỏ rằng một ánh xạ tồn tại cho mọi miền đơn liên khác $\mathbb{C}$. Chương 11 dùng định lý Montel và @exr:rmt-vitali cho các dãy hàm nguyên. Định lý đơn trị hóa mở rộng định lý ánh xạ tới các mặt Riemann: mọi mặt Riemann đơn liên đều tương đương bảo giác với mặt cầu, mặt phẳng hoặc đĩa.

## Sách khác

[@ahlfors1979, Chapters 5 and 6] trình bày họ chuẩn tắc ở Chapter 5, và ở Chapter 6 chứng minh định lý ánh xạ bằng phương pháp cực trị và tìm ánh xạ của các đa giác. [@steinshakarchi2003, Chapter 8] chứng minh định lý Montel và định lý ánh xạ, và tìm ánh xạ của các đa giác bằng tích phân Schwarz-Christoffel.

Trong Mathlib [@mathlib2026], sự hội tụ đều địa phương là `TendstoLocallyUniformlyOn`, và `TendstoLocallyUniformlyOn.differentiableOn` nói rằng giới hạn của các hàm chỉnh hình là chỉnh hình. Định lý Arzelà-Ascoli là `BoundedContinuousFunction.arzela_ascoli`, như trong @exr:rmt-lean. Bổ đề Schwarz là `Complex.dist_le_div_mul_dist_of_mapsTo_ball`. Tệp `Mathlib/Analysis/Complex/RiemannMapping.lean` chứa các bước đầu của chứng minh định lý ánh xạ dưới dạng các bổ đề private. Định lý Montel, định lý ánh xạ, định lý Carathéodory và định lý một phần tư chưa có trong Mathlib.

## Liên kết

N3, Chapter 10 chứng minh định lý Arzelà-Ascoli được dùng trong định lý Montel. N2, Chương 13 phát biểu định lý đường cong Jordan, được dùng trong @thm:rmt-caratheodory, và G5, Mục 7.6 chứng minh nó. G1 trình bày các không gian đơn liên trong tôpô. G6 trình bày các mặt Riemann và định lý đơn trị hóa. N7 trình bày $H(U)$ như một không gian Fréchet, một không gian mêtric đầy đủ với một mêtric giống @eq:rmt-metric.
