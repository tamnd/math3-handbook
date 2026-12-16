---
title: "Ghi chú"
source: content/S18-exponentials-and-logarithms/10-half-lives/notes.md
source_hash: "d2175005"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các nhà buôn đã biết đến thời gian nhân đôi từ rất lâu trước khi có lôgarit. Cuốn Summa de arithmetica của Luca Pacioli, in ở Venice năm 1494, bảo người đọc chia 72 cho lãi suất để tìm số năm mà một khoản tiền tăng gấp đôi [@vacca1915]. Pacioli không đưa ra lý do. Lý do là $100 \ln 2 \approx 69.3$, một con số được tìm ra hơn một thế kỷ sau. Năm 1798 Thomas Malthus viết rằng một dân số được tự do tăng trưởng thì nhân đôi trong khoảng 25 năm, trong khi lương thực của nó chỉ tăng theo những bước bằng nhau [@malthus1798].

Chu kỳ bán rã ra đời cùng với hiện tượng phóng xạ. Năm 1900 Ernest Rutherford phát hiện rằng một chất khí phóng xạ sinh ra từ thori mất một nửa độ phóng xạ của nó trong khoảng một phút [@rutherford1900]. Độ phóng xạ của nó giảm theo một quy luật hàm mũ, nên mỗi phút tiếp theo lại làm phần còn lại giảm một nửa [@rutherford1905]. Năm 1902 ông và Frederick Soddy giải thích hiện tượng phóng xạ là một biến đổi hóa học trong đó các loại vật chất mới được tạo thành [@rutherford1902].

Willard Libby và nhóm của ông chứng tỏ vào năm 1949 rằng cacbon-14 có thể định tuổi gỗ đã biết tuổi, chẳng hạn gỗ từ lăng mộ của các vua Ai Cập [@arnold1949]. Libby nhận giải Nobel Hóa học năm 1960. Giá trị chu kỳ bán rã của ông là 5568 năm. Năm 1962 một hội nghị ở Cambridge đưa ra giá trị tốt hơn là 5730 năm [@godwin1962]. @fig:hlf-timeline cho thấy các mốc chính.

::: figure fig:hlf-timeline {fig=s18-hlf-timeline width=0.95}
Từ quy tắc 72 đến phương pháp định tuổi bằng cacbon: cuốn Summa của Pacioli (1494), Malthus về dân số (1798), chu kỳ bán rã của khí thori do Rutherford tìm ra (1900), những niên đại cacbon đầu tiên (1949) và chu kỳ bán rã 5730 năm của cacbon-14 (1962).
:::

## Kiến thức này dẫn tới đâu

Chương 11 đặt cả hai trục trên một thang lôgarit và đo âm thanh, độ axit và động đất. Trong N1 Giải tích, mô hình hàm mũ đến từ phương trình $Q' = kQ$: tốc độ thay đổi tỉ lệ với lượng hiện có. Các nghiệm của nó là $Q(t) = Q(0)\,e^{kt}$, và thời gian nhân đôi cũng như chu kỳ bán rã là $\frac{\ln 2}{|k|}$. Giải tích cũng chứng minh $e^x \ge 1 + x$, điều mà ta đã thừa nhận trong @rem:hlf-tangent. Trong S20 Dãy số và chuỗi, các liều thuốc của @prop:hlf-doses và @exr:hlf-any-interval trở thành các chuỗi hình học, và giới hạn $\frac{D}{1 - q}$ của chúng là tổng của một chuỗi vô hạn. Simmons [@simmons1981] và Axler [@axler2012] cho thêm nhiều bài toán, và Maor [@maor1994] kể câu chuyện về $e$.
