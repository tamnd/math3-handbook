---
title: "Tích phân Monte Carlo và định lý giới hạn trung tâm"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/index.md
source_hash: "c636a250"
translator: agent
reviewed_by: ""
---

Để tính một tích phân, hãy lấy các điểm ngẫu nhiên, tính giá trị của hàm tại các điểm đó, rồi lấy trung bình. Chương này nghiên cứu kỹ ước lượng thô đó. Ta chứng minh khi nào nó hội tụ, sai số của nó lớn đến mức nào, cách đưa ra một khoảng có độ phủ đã biết, và khi nào thì dừng. Ta cũng chứng minh rằng trong nhiều chiều, không quy tắc tất định nào đạt được tốc độ của nó trên mọi hàm Lipschitz. Cuối cùng, ta chứng minh rằng không quy tắc ngẫu nhiên tuyến tính nào vượt tốc độ của nó trên mọi hàm có phương sai 1.

::: figure fig:mcin-opening {fig=c13-mcin-opening width=0.5}
Một nghìn điểm đều trong hình vuông đơn vị, lấy với một hạt giống cố định. Các điểm nằm trong phần tư hình tròn $x^2 + y^2 \le 1$ được tô kín, và các điểm nằm ngoài để rỗng. Tỉ lệ các điểm tô kín ước lượng diện tích của phần tư hình tròn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một tích phân thành một kỳ vọng $\theta = \pi(f)$, ước lượng nó bằng ước lượng thô, và chứng minh rằng ước lượng hội tụ hầu chắc chắn khi $f \in L^1(\pi)$;
- dựng khoảng $\hat{\theta}_n \pm z s_n/\sqrt{n}$, chứng minh rằng độ phủ của nó tiến tới $1 - a$, và chặn sai số của độ phủ bằng định lý Berry-Esseen;
- chọn $n$ cho một sai số và một độ tin cậy cho trước bằng các bất đẳng thức Chebyshev và Hoeffding, và chứng minh cận của trung vị của các trung bình;
- so sánh hai ước lượng bằng phương sai nhân chi phí của chúng, và tìm chi phí của một biến cố hiếm;
- chứng minh rằng mọi quy tắc tất định với $n$ nút có sai số ít nhất $c_d n^{-1/d}$ trên các hàm Lipschitz của $d$ biến;
- chứng minh rằng mọi quy tắc ngẫu nhiên tuyến tính có sai số ít nhất $n^{-1/2}$ trên các hàm có phương sai không quá 1;
- dùng một quy tắc dừng tuần tự, và nói vì sao một mẫu ban đầu nhỏ làm nó thất bại.

## Kiến thức cần có

Từ P1, bạn cần [[monte-carlo-estimator|ước lượng Monte Carlo]] thô và sai số của nó (@def:monte-carlo-estimator, @thm:monte-carlo-error). Bạn cũng cần [[variance|phương sai]] của một tổng các biến độc lập (@thm:variance-of-sum), và các bất đẳng thức Chebyshev và Hoeffding (@thm:chebyshev-inequality, @thm:hoeffding). Từ P3, bạn cần luật mạnh số lớn (@prop:slaw-iid-truncation) và định lý giới hạn trung tâm (@thm:chf-clt). Bạn cũng cần [[slutsky-lemma|bổ đề Slutsky]] (@thm:wconv-slutsky), định lý portmanteau (@thm:wconv-portmanteau) và [[berry-esseen-theorem|định lý Berry-Esseen]] (@thm:lind-berry-esseen). @sec:mcin-dimension so sánh với các quy tắc cầu phương của C1, Chương 6, và dùng [[midpoint-rule|công thức trung điểm]] của N1.
