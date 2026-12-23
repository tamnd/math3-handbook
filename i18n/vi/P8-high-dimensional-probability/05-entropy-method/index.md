---
title: "Bất đẳng thức log-Sobolev và phương pháp entropy của Herbst"
source: content/P8-high-dimensional-probability/05-entropy-method/index.md
source_hash: "24950cde"
translator: agent
reviewed_by: ""
---

Lấy $n$ biến chuẩn tắc độc lập và chỉ giữ lại biến lớn nhất. Với $n = 10^6$, biến lớn nhất này có độ lệch chuẩn là $0.25$, bằng một phần tư độ lệch chuẩn của một biến đơn lẻ. Trong @fig:lsi-maximum, phương sai của biến lớn nhất trong $n$ biến giảm chậm khi $n$ tăng.

::: figure fig:lsi-maximum {fig=p8-lsi-maximum width=0.8 panels=1}
Phương sai của biến lớn nhất trong $n$ biến $N(0, 1)$ độc lập (nét liền, với các chấm tại các lũy thừa của $10$) và cận $1$ của @thm:lsi-poincare (nét đứt). Thang của $n$ là thang lôgarit.
:::

Giá trị lớn nhất là một hàm $1$-Lipschitz, và @thm:cms-gauss nói rằng mọi hàm $1$-Lipschitz trong không gian Gauss đều có các dao động bị chặn. Chứng minh ở đó quay một vectơ Gauss đến một bản sao của nó, nên cần tính đối xứng của phân phối Gauss. Hằng số trong số mũ của định lý đó cũng không phải là hằng số tốt nhất.

Chương này trình bày một phương pháp khác. Phương pháp này hỏi hàm biến thiên bao nhiêu khi chỉ một tọa độ thay đổi, rồi cộng các câu trả lời lại. Phương pháp dùng được cho mọi phân phối tích. Trong không gian Gauss, nó cho hằng số tốt nhất mà không cần đến phép quay hay bất đẳng thức đẳng chu.

## Mục tiêu

Sau chương này bạn có thể:

- chặn phương sai của một hàm của các biến độc lập bằng các thay đổi của hàm theo từng tọa độ;
- tính entropy của một biến ngẫu nhiên, và dùng công thức đối ngẫu của entropy;
- so sánh hai phân phối bằng entropy tương đối, biến phân toàn phần và chi phí vận tải;
- chứng minh bất đẳng thức Sobolev lôgarit trên hình lập phương rồi chuyển sang không gian Gauss bằng định lý giới hạn trung tâm;
- biến một bất đẳng thức cho entropy thành một cận đuôi bằng lập luận Herbst;
- chứng minh các cận đuôi kiểu Poisson cho các hàm tự chặn;
- với một hàm cho trước, chọn được phương pháp thích hợp trong các Chương 3 đến 5.

## Kiến thức cần có

Chương 1: @eq:sgv-h, @eq:sgv-h-lower. Chương 3: @lem:cms-smoothing. P1: @thm:chernoff-bound, @lem:lln-hoeffding-lemma, @thm:mgf-moments, @def:total-variation, @def:coupling. P3: @def:wconv-weak, @thm:lind-multivariate, @def:ldev-relative-entropy. N6: @thm:fub-tonelli, @thm:fub-fubini, @thm:mct-dominated, @thm:mct-fatou, @thm:lsp-holder, @thm:radn-radon-nikodym. A1: @thm:spectral-real.

Trong chương này, $X = (X_1, \ldots, X_n)$ có các tọa độ độc lập, và $X_i$ nhận giá trị trong một không gian đo được $S_i$. Các $\varepsilon_i$ là các dấu ngẫu nhiên độc lập, $\varepsilon = (\varepsilon_1, \ldots, \varepsilon_n)$, còn $g$ là một vectơ Gauss chuẩn tắc. Ta đặt $0 \log 0 = 0$, và $\log$ là lôgarit tự nhiên.

Các chương trình nằm trong `examples/P8/entropy/`.
