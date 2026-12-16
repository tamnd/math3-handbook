---
title: "Đường cong chuẩn"
source: content/S22-statistics/04-normal-curve/index.md
source_hash: "3490d60b"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối 100 lần và đếm số lần ra mặt ngửa. Khả năng số đếm nằm từ 45 đến 55 là bao nhiêu? Ở S21 bạn đã gặp phân phối nhị thức, nên bạn có thể viết câu trả lời thành một tổng 11 số hạng:
$$ P(45 \le X \le 55) = \sum_{k=45}^{55} \binom{100}{k} \left(\frac12\right)^{100} . $$
Mỗi số hạng chứa một hệ số nhị thức có từ 30 chữ số trở lên. Máy tính cho tổng bằng 0.7287. @fig:nor-opening cho thấy xác suất của 30 đến 70 lần ngửa dưới dạng các cột có độ rộng 1, để diện tích của mỗi cột là xác suất của nó.

::: figure fig:nor-opening {fig=s22-nor-opening width=0.95}
Xác suất được $k$ lần ngửa trong 100 lần tung một đồng xu cân đối, với $k = 30$ đến 70. Các cột đậm hơn là các số đếm từ 45 đến 55, có tổng diện tích 0.7287. Đường cong trơn là đường cong chuẩn có trung bình 50 và độ lệch chuẩn 5.
:::

Đỉnh của các cột nằm sát một đường cong trơn có hình quả chuông. Diện tích dưới đường cong này từ 44.5 đến 55.5 cũng bằng 0.7287, chính xác đến bốn chữ số thập phân. Ta có thể tìm diện tích này bằng một con số từ một bảng ngắn, và không cần đến các hệ số nhị thức lớn. Đường cong đó là đường cong chuẩn, chủ đề của chương này. Nó mô tả số đếm khi tung đồng xu, nhiều số đo trong khoa học, và, ở Chương 8, cách một trung bình mẫu thay đổi từ mẫu này sang mẫu khác.

::: note {for=teachers}
Mục 1 biến biểu đồ tần số ghép nhóm theo thang mật độ của Chương 2 thành một đường cong mật độ, trong đó diện tích là tỉ lệ. Mục 2 cho công thức của đường cong chuẩn tắc và chứng minh hình dạng của nó từ các quy tắc cho $e^x$ ở S18. Công thức và tổng diện tích bằng 1 được dùng mà không chứng minh, trong một nhận xét. Mục 3 định nghĩa $\Phi$, cho một bảng, và chứng minh các quy tắc về diện tích từ tính đối xứng của đường cong. Mục 4 thu được mọi đường cong chuẩn từ đường cong chuẩn tắc bằng các phép biến đổi đồ thị của S17, và chứng minh quy tắc 68-95-99.7. Mục 5 so sánh dữ liệu với đường cong chuẩn. Lỗi thường gặp là đọc chiều cao của đường cong như một xác suất. Hãy nhấn mạnh rằng chỉ diện tích mới là tỉ lệ, và mọi câu hỏi về diện tích đều bắt đầu bằng một hình phác.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. giải thích đường cong mật độ là gì và vì sao một diện tích dưới nó là một tỉ lệ;
2. nêu hình dạng của đường cong chuẩn tắc và chứng minh rằng nó đối xứng, cao nhất tại 0 và giảm về hai phía;
3. tìm diện tích dưới đường cong chuẩn tắc bằng bảng giá trị của $\Phi$ và các quy tắc $\Phi(-z) = 1 - \Phi(z)$ và $\Phi(b) - \Phi(a)$;
4. tìm diện tích dưới một đường cong chuẩn với trung bình và độ lệch chuẩn bất kỳ, và dùng quy tắc 68-95-99.7;
5. đánh giá xem một dãy dữ liệu có gần chuẩn không, và nói vì sao một số dãy thì không.

## Bạn cần gì

Từ Chương 2, bạn cần biểu đồ tần số ghép nhóm theo thang mật độ, trong đó diện tích của một cột là tỉ lệ dữ liệu thuộc cột đó. Từ Chương 3, bạn cần trung bình $\bar{x}$ và độ lệch chuẩn $\sigma$ của một dãy. Từ S18, bạn cần số $e$ và hình dạng đồ thị của $b^x$ với $b > 1$ (@thm:expf-shape). Từ S17, bạn cần các phép biến đổi đồ thị (@thm:tr-horizontal, @thm:tr-vertical-stretch, @thm:tr-horizontal-stretch, @thm:tr-combined). Từ S21, bạn cần phân phối nhị thức, với trung bình $np$ và độ lệch chuẩn $\sqrt{np(1 - p)}$.
