---
title: Ghi chú
source: content/N1-calculus/07-derivative/notes.md
source_hash: "d0328e00"
translator: agent
reviewed_by: ""
---

## Lịch sử

Isaac Newton đặt nền móng cho phép tính vi tích phân trong thời gian Đại học Cambridge phải đóng cửa vì bệnh dịch hạch vào những năm 1660. Ông xem một đại lượng như đang chảy theo thời gian và gọi tốc độ biến thiên của nó là fluxion. Chuyên luận của ông về phương pháp fluxion được viết năm 1671 nhưng mãi đến năm 1736 mới được xuất bản [@oconnor2000n]. Gottfried Wilhelm Leibniz phát triển phép tính của mình ở Paris từ năm 1672 đến năm 1676. Bài báo đầu tiên của ông về nó xuất hiện năm 1684 trên tạp chí *Acta Eruditorum*, với ký hiệu $d$ và các quy tắc cho lũy thừa, tích và thương, nhưng không có chứng minh [@oconnor1998l]. Về sau, hai ông và những người theo họ đã tranh chấp lâu dài về quyền ưu tiên. Ký hiệu của Leibniz chiếm ưu thế ở lục địa châu Âu, và $\frac{dy}{dx}$ vẫn còn được dùng đến nay.

Cả Newton và Leibniz đều làm việc với những đại lượng “vô cùng bé” nhưng khác không, và những người phê phán phép tính vi tích phân hỏi một đại lượng như vậy là gì. Câu trả lời của chương này, giới hạn của các tỉ sai phân, đến cùng với công trình của Cauchy vào những năm 1820. Hairer và Wanner [@hairer2008] đi theo lịch sử này, với các phép tính gốc.

Trong một thời gian dài, các nhà toán học tin rằng một hàm liên tục có đạo hàm tại hầu hết các điểm. Năm 1872, Weierstrass đưa ra một hàm liên tục không có đạo hàm tại bất kỳ điểm nào [@oconnor1998w]. Năm 1899, Baire chứng minh trong luận án của mình rằng giới hạn của một dãy hàm liên tục thì liên tục tại các điểm của một tập trù mật [@baire1899]. Đạo hàm là một giới hạn như vậy, và điều này cho ta @exr:der-baire.

## Đi tiếp từ đây

Chương 8 chứng minh định lý giá trị trung bình và rút ra các hệ quả của dấu của $f'$: ở nơi nó dương, $f$ tăng. Chương 9 thêm các đạo hàm cấp cao vào tiếp tuyến và thu được các đa thức Taylor, với các chặn cho sai số. Chương 11 chỉ ra rằng phép lấy tích phân đảo ngược phép lấy đạo hàm. Chương 13 dùng tiếp tuyến để giải phương trình bằng phương pháp Newton, và xử lý các sai số làm tròn của @exr:der-quotient-compute. Chương 16 chứng minh rằng $\exp' = \exp$, $\sin' = \cos$ và $\cos' = -\sin$, rồi @thm:inverse-derivative cho đạo hàm của $\ln$, $\arcsin$ và $\arctan$. Với hàm nhiều biến, đạo hàm tại một điểm là ánh xạ tuyến tính của @prop:linear-approximation, và quy tắc dây chuyền trở thành tích của các ma trận.

## Sách khác

Spivak [@spivak2008, Chương 9 và 10] xây dựng đạo hàm và các quy tắc của nó với nhiều bài tập, và trình bày đạo hàm của hàm ngược trong Chương 12. Abbott [@abbott2015, Chương 5] bắt đầu từ câu hỏi đạo hàm có liên tục hay không, và xây dựng một hàm liên tục không có đạo hàm tại bất kỳ điểm nào. Rudin [@rudin1976, Chương 5] đưa ra các định nghĩa và các quy tắc trong vài trang, với quy tắc dây chuyền được chứng minh như trong @sec:der-rules.
