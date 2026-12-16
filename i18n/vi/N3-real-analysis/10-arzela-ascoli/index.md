---
title: Tính đồng liên tục và định lý Arzelà-Ascoli
source: content/N3-real-analysis/10-arzela-ascoli/index.md
source_hash: "0c9ee3ca"
translator: agent
reviewed_by: ""
---

Một dãy số thực bị chặn có một dãy con hội tụ. Một dãy hàm liên tục bị chặn thì không nhất thiết có một dãy con hội tụ đều. @fig:asc-opening cho thấy hai dãy hàm nhận giá trị trong $[-1, 1]$. Các hàm $\sin nx$ ngày càng dốc hơn, và không có dãy con nào hội tụ đều. Các hàm $\sin(x + n)$ đều có độ dốc nhiều nhất là $1$, và một số hàm trong đó nằm gần $\sin x$. Có một dãy con hội tụ đều. Khác biệt nằm ở một cận cho độ dốc, hay tổng quát hơn, ở một môđun liên tục chung.

::: figure fig:asc-opening {fig=n3-asc-opening width=1}
Hai dãy hàm nhận giá trị trong $[-1, 1]$. (a) Các hàm $\sin nx$ trên $[0, \pi]$ với $n = 1, 2, 4, 8$. Chúng dốc dần khi $n$ tăng, và không có dãy con nào hội tụ đều. (b) Các hàm $\sin(x + n)$ trên $[0, 2\pi]$ với $n = 6, 19, 25, 44$, với $\sin x$ vẽ nét đứt. Tất cả đều có độ dốc nhiều nhất là $1$. Các số $n - 2\pi k$ gần $0$ nhất là $-0.283$, $0.150$, $-0.133$ và $0.018$, nên bốn hàm này nằm gần $\sin x$.
:::

Một họ hàm là đồng liên tục khi, với một $\varepsilon$ cho trước, một số $\delta$ dùng được cho mọi hàm của họ. Định lý Arzelà và Ascoli nói rằng một tập con của $C(K)$, với $K$ là một không gian compact, là compact khi và chỉ khi nó đóng, bị chặn và đồng liên tục. Vậy định lý mô tả các tập compact của một không gian vô hạn chiều, nơi mà theo Chương 7, đóng và bị chặn là chưa đủ.

Định lý biến các nghiệm xấp xỉ thành nghiệm đúng. Các đa giác Euler với bước ngày càng nhỏ tạo thành một họ đồng liên tục, và một dãy con hội tụ đều cho một nghiệm của $y' = f(t, y)$ với mỗi hàm liên tục $f$. Đó là định lý tồn tại Peano, định lý này không cần điều kiện Lipschitz và không cho tính duy nhất. Các toán tử tích phân với nhân liên tục biến hình cầu đơn vị của $C[a, b]$ thành một tập đồng liên tục, nên chúng là các toán tử compact. Mục cuối tìm các tập compact của $c_0$ và một đường cong có độ dài nhỏ nhất, và chỉ hướng tới các họ chuẩn tắc của giải tích phức.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định một họ hàm có đồng liên tục tại một điểm, đồng liên tục, hay đồng liên tục đều hay không, và chứng minh rằng tính đồng liên tục trên một không gian compact là đều;
- chứng minh rằng một họ đồng liên tục trên một không gian compact, bị chặn tại mỗi điểm, thì bị chặn đều;
- chứng minh định lý Arzelà-Ascoli bằng lập luận đường chéo, và dùng nó để quyết định một tập hàm liên tục có compact hay không;
- chứng minh định lý tồn tại Peano bằng các đa giác Euler, và tìm nhiều nghiệm của $y' = \sqrt{|y|}$ đi qua $0$;
- tính các đa giác Euler bằng một chương trình kiểm tra cận cho độ dốc của chúng;
- chứng minh rằng các toán tử tích phân với nhân liên tục là compact, và giới hạn theo chuẩn của các toán tử compact là compact;
- tìm các tập compact của $c_0$, và chứng minh rằng trong số các đường cong Lipschitz nằm trong một tập compact có một đường cong có độ dài nhỏ nhất.

## Kiến thức cần có

Từ Chương 4, bạn cần ba dạng của tính compact, tính hoàn toàn bị chặn và lập luận đường chéo cho tích đếm được (@thm:cpt-sequential-equivalence, @def:cpt-epsilon-net, @cor:cpt-closed-totally-bounded, @thm:cpt-countable-product). Từ Chương 5, bạn cần tính liên tục đều và môđun liên tục (@thm:mcont-heine-cantor, @def:mcont-modulus). Từ Chương 7 và 8, bạn cần các không gian Banach $C(K)$ và $c_0$, các ánh xạ tuyến tính bị chặn, hình cầu đơn vị compact và các phương trình tích phân (@thm:nsp-ck-banach, @def:nsp-operator-norm, @cor:nsp-compact-ball, @def:cmap-integral-equation, @thm:cmap-picard-local). Từ N1, bạn cần định lý Bolzano-Weierstrass, phương pháp Euler và dạng tích phân của một bài toán giá trị ban đầu (@thm:bolzano-weierstrass, @def:euler-method, @lem:ode-integral-equation).
