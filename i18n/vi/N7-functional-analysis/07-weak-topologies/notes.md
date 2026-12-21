---
title: Ghi chú
source: content/N7-functional-analysis/07-weak-topologies/notes.md
source_hash: "08faa919"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1906, Hilbert dùng sự hội tụ yếu trong bài thông báo thứ tư về các phương trình tích phân, cho các dạng bị chặn theo vô hạn biến [@hilbert1906]. Năm 1909, Riesz chỉ ra rằng các phiếm hàm bị chặn trên $C[a, b]$ là các tích phân Stieltjes [@riesz1909], nhờ đó sự hội tụ yếu-sao của Mục 7.4 trở thành một sự hội tụ của các hàm có biến phân bị chặn. Năm 1912, Helly chứng minh rằng một dãy bị chặn các hàm đơn điệu có một dãy con hội tụ tại mỗi điểm [@helly1912]. Cùng với định lý Riesz, đây là một dạng của @prop:wtop-sequential cho $C[a, b]^*$.

Cuốn sách năm 1932 của Banach nghiên cứu sự hội tụ yếu của các dãy và sự hội tụ yếu-sao của các phiếm hàm, và chứng minh rằng một dãy bị chặn các phiếm hàm trên một không gian khả li có một dãy con hội tụ yếu-sao [@banach1932]. Năm 1933, Mazur chứng minh rằng các tập lồi đóng tách được khỏi các điểm nằm ngoài chúng, và rút ra các hệ quả cho các tập lồi đóng [@mazur1933]. Năm 1935, Tychonoff chỉ ra rằng mỗi tích của các không gian compact là compact [@tychonoff1935].

Năm 1938, Goldstine chứng minh rằng ảnh của hình cầu trù mật yếu-sao trong hình cầu của song đối ngẫu [@goldstine1938]. Năm 1940, Alaoglu chứng minh rằng hình cầu đối ngẫu là compact yếu-sao [@alaoglu1940]. Cũng trong năm đó, Krein và Milman chứng minh rằng một tập lồi compact yếu-sao trong một không gian đối ngẫu là bao lồi đóng của các điểm cực biên của nó [@kreinmilman1940]. Năm 1959, de Branges đưa ra chứng minh định lý Stone-Weierstrass của Mục 7.7 [@debranges1959].

## Đi tiếp từ đây

Chương 9 chỉ ra rằng một toán tử compact biến các dãy hội tụ yếu thành các dãy hội tụ theo chuẩn. Chương 11 trang bị cho tập các đặc trưng của một đại số Banach giao hoán tôpô yếu-sao, và định lý Banach-Alaoglu làm cho nó thành một không gian compact. Chương 12 đặt tôpô yếu và tôpô yếu-sao vào trong lớp các không gian lồi địa phương.

Các độ đo bất biến của Mục 7.5 mở đầu lý thuyết ergodic của N16. Phương pháp trực tiếp của Mục 7.6 là bước đầu tiên tới các nghiệm yếu của các phương trình elliptic của N11.

## Sách khác

[@brezis2011, Chapter 3] trình bày tôpô yếu và tôpô yếu-sao, định lý Banach-Alaoglu, các không gian phản xạ và khả li, và bổ đề Mazur, cùng với các ứng dụng vào bài toán cực tiểu hóa. [@folland1999, Section 5.4] chứng minh định lý Alaoglu bằng định lý Tychonoff, như trong Mục 7.5. [@albiackalton2016, Chapter 2] chứng minh định lý Schur về $\ell^1$.

Mathlib có tôpô yếu của một không gian dưới dạng `WeakSpace` và tôpô yếu-sao của đối ngẫu dưới dạng `WeakDual` [@mathlib2026]. Định lý Banach-Alaoglu là `WeakDual.isCompact_closedBall`, với dạng tập cực `WeakDual.isCompact_polar` và tập cực `WeakDual.polar`. Với một không gian khả li, `WeakDual.isSeqCompact_closedBall` cho tính compact theo dãy của @prop:wtop-sequential. Bao lồi đóng là `closedConvexHull`, và các điểm cực biên của một tập là `Set.extremePoints`. Định lý Krein-Milman là `closure_convexHull_extremePoints`, với `IsCompact.extremePoints_nonempty` cho sự tồn tại của một điểm cực biên. Mathlib phát biểu định lý này trong mọi không gian lồi địa phương Hausdorff, bao gồm cả hai trường hợp của @thm:wtop-krein-milman.
