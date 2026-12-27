---
title: "Ghi chú"
source: content/N24-integral-equations/04-abel-radon/notes.md
source_hash: "f4a2058c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong cuốn sách về đồng hồ quả lắc, Christiaan Huygens chỉ ra rằng một vật trên đường cycloid cần cùng một thời gian từ mỗi độ cao [@huygens1673]. Ông dùng hình học, trước khi phép tính vi tích phân được công bố.

Niels Henrik Abel đảo ngược câu hỏi. Năm 1823, ông công bố các bài báo trong một tạp chí mới của Na Uy, tạp chí của Christopher Hansteen. Một trong các bài đó có lời giải đầu tiên của một phương trình tích phân [@oconnor1998ab]. Một bài báo ngắn bằng tiếng Đức ra đời tiếp theo vào năm 1826, trong tập đầu tiên của tạp chí Crelle [@abel1826c]. Bài này xét nhân với mọi số mũ nằm giữa 0 và 1.

Năm 1917, Johann Radon hỏi làm sao tìm được một hàm trên mặt phẳng từ các tích phân của hàm ấy trên các đường thẳng. Lời đáp trong @sec:abeq-radon là của ông, và một bản dịch tiếng Anh của bài báo ra đời năm 1986 [@radon1917].

Năm 1956, Allan Cormack, một giảng viên vật lý ở Cape Town, làm việc tại một bệnh viện một ngày rưỡi mỗi tuần và thấy người ta lập kế hoạch điều trị bằng bức xạ như thế nào. Liều lượng phụ thuộc vào việc mô trên đường đi của tia hấp thụ tia mạnh đến mức nào. Vì vậy ông hỏi làm sao tìm được độ hấp thụ bên trong cơ thể bằng các phép đo từ bên ngoài. Ông không tìm thấy gì trong tài liệu và giải bài toán bằng chuỗi Fourier theo góc, như trong @sec:abeq-support. Các bài báo của ông năm 1963 và 1964 hầu như không có hồi âm [@cormack1963; @cormack1964]. Mãi đến những năm 1970, ông mới biết đến công trình của Radon. Ông kể điều này trong bài giảng đọc khi nhận giải Nobel về y học năm 1979 [@cormack1979]. Godfrey Hounsfield, người chế tạo máy quét đầu tiên, nhận giải cùng với ông.

Sigurdur Helgason chứng minh định lý về giá cho các hàm giảm nhanh hơn mọi lũy thừa, trong không gian có số chiều bất kỳ [@helgason1965]. Ông và Donald Ludwig mô tả ảnh của biến đổi Radon [@ludwig1966].

Độ lớn của các giá trị kỳ dị của $J^\beta$ được nghiên cứu muộn hơn nhiều. Giới hạn chính xác trong @sec:abeq-loss được chứng minh trong [@dostanic1993] với $\beta \le \frac12$ và trong [@vugorenflo1995] với mọi cấp. Các cận chặt với một số hạng sai số có trong [@burman2007].

## Đi tiếp từ đây

Nhân $(t - s)^{-\alpha}$ chỉ nằm ở một phía của đường chéo. Chương 7 xét các nhân có tính kỳ dị mạnh hơn ở cả hai phía, khi đó tích phân chỉ tồn tại dưới dạng giá trị chính. Chương 12 xem xét các phương pháp số. Ở đó, nhân của Abel lại xuất hiện, với các phương pháp chính xác hơn phương pháp của @alg:abeq-invert.

Với dữ kiện có sai số, người ta không dùng nguyên dạng các công thức của chương này. Người ta làm giảm các tần số cao, như trong C6, hoặc dùng các phương pháp của @sec:hske-tikhonov.

## Sách khác

Cuốn [@gorenflovessella1991] chỉ viết về phương trình Abel, với nhiều ứng dụng và với lý thuyết về tính ổn định của phương trình này. Cuốn [@kress2014] xét các phương trình kỳ dị yếu như một phần của lý thuyết tổng quát. Cuốn [@natterer2001] là cuốn sách chuẩn về toán học của chụp cắt lớp. Cuốn này có công thức Radon, công thức Cormack và định lý về ảnh trong mọi số chiều, và còn có việc lấy mẫu và các thuật toán.

Trong Mathlib [@mathlib2026], tích phân đứng sau phép nghịch đảo Abel là `Complex.betaIntegral`. Công thức với $\Gamma$ là `Complex.Gamma_mul_Gamma_eq_betaIntegral`, và công thức phản xạ Euler là `Complex.Gamma_mul_Gamma_one_sub`, với `Real.Gamma_mul_Gamma_one_sub` cho số thực. Điều kiện Hölder của @prop:abeq-smoothing là `HolderWith`. Mathlib không có tích phân cấp phân số, không có phương trình Abel và không có biến đổi Radon.
