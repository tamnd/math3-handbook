---
title: "Độ đo Hausdorff và các định lý phủ"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/index.md
source_hash: "96a5be86"
translator: agent
reviewed_by: ""
---

Hãy cắt một tờ giấy thành các mảnh nhỏ có hình dạng tùy ý. Hãy đo đường kính của mỗi mảnh, tức là khoảng cách lớn nhất giữa hai điểm của nó, rồi cộng bình phương của các số này. Tổng phụ thuộc vào hình dạng của các mảnh. Hình dạng nào làm cho tổng nhỏ?

::: figure fig:hcov-opening {fig=n20-hcov-opening width=0.95}
Một hình tròn có diện tích $1$, được phủ theo ba cách. Với các hình vuông, tổng các bình phương đường kính tiến tới $2$ khi các hình vuông nhỏ dần, và với các hình lục giác đều, nó tiến tới $1.540$. Các hình tròn ở bên phải để lại các khe hở. Nếu các hình tròn ngày càng nhỏ lấp đầy các khe hở, sai khác một tập có độ đo không, thì tổng là $1.273$.
:::

Đây là câu hỏi đằng sau độ đo Hausdorff, thứ đo một tập bằng các phép phủ rẻ nhất của nó với các tập nhỏ. Độ đo này liên hệ với thể tích như thế nào? N6 đã để lại khoảng trống này. Một định lý về thể tích lớn nhất của một tập có đường kính cho trước sẽ lấp khoảng trống đó.

Nửa thứ hai của chương so sánh các độ đo. Nếu khối lượng của các hình cầu nhỏ bán kính $r$ vào khoảng $c \, r^s$, thì điều này nói gì về tập mà độ đo sống trên đó? Công cụ là một định lý phủ không bao giờ phóng to một hình cầu.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán với hằng số biến độ đo Hausdorff thành độ dài, diện tích và thể tích;
- đối xứng hóa một tập, và dùng nó để chứng minh bất đẳng thức đẳng kính;
- lấp đầy một tập mở bằng các hình cầu rời nhau, cho độ đo Lebesgue và cho một độ đo Radon bất kỳ;
- tìm đạo hàm của một độ đo Radon theo một độ đo Radon khác, và tách ra phần kỳ dị;
- so sánh một độ đo với độ đo Hausdorff bằng các mật độ của nó;
- lấy giới hạn yếu-sao của các độ đo vectơ, và nói điều gì có thể mất đi.

## Kiến thức cần có

Từ N6: độ đo ngoài và các tập Borel của nó (@thm:haus-metric-borel), độ đo Hausdorff (@def:haus-measure, @thm:haus-properties), và bổ đề phủ Vitali (@thm:ldiff-vitali-lemma). Bạn cũng cần độ đo Radon (@def:rmk-radon, @thm:rmk-regular), định lý biểu diễn (@thm:rmk-riesz), và các định lý của Radon và Nikodym (@thm:radn-radon-nikodym) và của Lebesgue (@thm:radn-lebesgue-decomposition). Từ N7: hội tụ yếu-sao (@def:wtop-weak-star, @prop:wtop-sequential).

Trong $\mathbb{R}^n$, $B(x, r)$ là hình cầu mở và $\overline{B}(x, r)$ là hình cầu đóng có bán kính $r > 0$. Mọi phép phủ đều đếm được, hữu hạn hoặc vô hạn. Ta viết $|A|$ cho độ đo Lebesgue của $A \subset \mathbb{R}^n$, và cho độ đo ngoài nếu $A$ không đo được. Một *độ đo Radon* trên một tập mở $\Omega \subset \mathbb{R}^n$ là một độ đo Borel hữu hạn trên các tập compact. Theo @thm:rmk-regular, một độ đo như vậy là chính quy. Với một tập bất kỳ $A \subset \Omega$, ta viết $\mu(A)$ cho cận dưới đúng của $\mu(U)$ trên các tập mở $U$ có $A \subset U \subset \Omega$. Đây là một độ đo ngoài. Nó có các giá trị cũ trên các tập Borel, và $\mu(A) = \mu(A \cap B) + \mu(A \setminus B)$ với mọi $A$ và mọi tập Borel $B$.
