---
title: Dữ liệu và thống kê mô tả
source: content/P2-statistics/01-descriptive-statistics/index.md
source_hash: "111eae5e"
translator: agent
reviewed_by: ""
---

Mười bệnh nhân ngủ với mỗi loại trong hai loại thuốc vào những đêm khác nhau, và một bảng ghi số giờ ngủ thêm mà mỗi loại thuốc mang lại. Các hiệu số giữa hai loại thuốc, tính bằng giờ, là 1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6 và 1.4. @fig:desc-opening biểu diễn chúng. Chín hiệu số nằm giữa 0 và 2.4 giờ, và một hiệu số nằm xa ở 4.6 giờ. Trung bình là 1.58 giờ và trung vị là 1.3 giờ. Số nào mô tả dữ liệu tốt hơn, và mười con số này nói gì về bệnh nhân tiếp theo?

::: figure fig:desc-opening {fig=p2-desc-opening width=1}
Mười hiệu số của dữ liệu giấc ngủ dưới dạng các chấm trên một đường thẳng, với trung bình 1.58 và trung vị 1.3 được đánh dấu. Bên dưới các chấm là biểu đồ hộp: hộp chạy từ tứ phân vị dưới 1.0 đến tứ phân vị trên 1.8, và giá trị 4.6 nằm ngoài rào trên 3.0.
:::

Môn học S22 ở trường phổ thông trả lời câu hỏi thứ nhất bằng các số tóm tắt: trung bình, trung vị, độ lệch chuẩn và các tứ phân vị. Chương này giữ các số tóm tắt đó và thêm một mô hình. Ta coi dữ liệu là các giá trị của những biến ngẫu nhiên độc lập có chung một hàm phân phối $F$ chưa biết. Khi đó mỗi số tóm tắt là một biến ngẫu nhiên, và ta có thể hỏi nó hành xử thế nào khi mẫu lớn lên. Câu trả lời là tốt. Hàm phân phối thực nghiệm của dữ liệu hội tụ đều về $F$ với xác suất 1, và một dải có độ rộng biết trước chứa $F$ với một xác suất được chọn.

Chương có tám mục. Mục thứ nhất phát biểu mô hình. Hai mục tiếp theo định nghĩa các số tóm tắt về tâm và độ phân tán, các thống kê thứ tự và các phân vị mẫu, và chứng minh mỗi số tóm tắt cực tiểu hóa đại lượng nào. Mục 4 và 5 nghiên cứu hàm phân phối thực nghiệm và chứng minh định lý Glivenko-Cantelli. Mục 6 và 7 biến dữ liệu thành các hình vẽ để ước lượng một mật độ hay kiểm tra một hình dạng: biểu đồ tần số ghép nhóm, ước lượng mật độ hạt nhân và biểu đồ phân vị-phân vị. Mục cuối cùng xét dữ liệu có hai biến. Một gói Go tính mọi số tóm tắt của chương.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả dữ liệu như một mẫu độc lập cùng phân phối từ một hàm phân phối chưa biết, và nói mô hình giả định những gì;
- tính trung bình, trung vị, trung bình cắt tỉa, phương sai mẫu, độ lệch tuyệt đối trung vị và khoảng tứ phân vị, và nói số nào trong chúng bền vững trước một giá trị bất thường;
- chứng minh rằng trung bình cực tiểu hóa tổng bình phương các độ lệch, và một trung vị cực tiểu hóa tổng các độ lệch tuyệt đối;
- tính phương sai trong một lượt duyệt bằng phương pháp Welford, và giải thích vì sao công thức trong sách giáo khoa làm mất chữ số;
- tìm phân phối của một thống kê thứ tự, và tính các phân vị mẫu theo hai quy ước;
- chứng minh rằng hàm phân phối thực nghiệm không chệch và hội tụ hầu chắc chắn tại mỗi điểm, và chứng minh định lý Glivenko-Cantelli;
- vẽ một dải tin cậy cho $F$ từ bất đẳng thức của Dvoretzky, Kiefer và Wolfowitz;
- dựng một biểu đồ tần số ghép nhóm và một ước lượng mật độ hạt nhân, và giải thích cách độ rộng khoảng chia hay độ rộng băng đánh đổi độ chệch lấy phương sai;
- đọc một biểu đồ phân vị-phân vị chuẩn, và tính hiệp phương sai mẫu và hệ số tương quan mẫu của dữ liệu có hai biến.

## Kiến thức cần có

Từ P1, bạn cần hàm phân phối và hàm phân vị (@def:quantile-function, @thm:quantile-transform), và các biến ngẫu nhiên độc lập (@def:independent-random-variables). Bạn cũng cần kỳ vọng và phương sai (@thm:linearity-expectation, @thm:variance-of-sum), hiệp phương sai và hệ số tương quan (@def:covariance, @def:correlation), phân phối nhị thức (@def:binomial), và luật mạnh số lớn (@thm:strong-law, @cor:lln-frequency). Từ S13 và S22, bạn cần các số tóm tắt ở trường phổ thông: các tứ phân vị, biểu đồ hộp, biểu đồ tần số ghép nhóm và biểu đồ phân vị chuẩn. Từ N1, bạn cần tích phân và khai triển Taylor của một hàm trơn.
