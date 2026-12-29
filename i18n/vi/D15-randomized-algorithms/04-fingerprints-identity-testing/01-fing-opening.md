---
title: "Hai tệp này có giống nhau không?"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/01-fing-opening.md
source_hash: "bd3c164f"
translator: agent
reviewed_by: ""
---

Alice sống ở một thành phố và Bob ở một thành phố khác. Mỗi người có một tệp gồm $n = 10^6$ bit, và họ muốn biết hai tệp có bằng nhau không. Họ nói chuyện được qua một đường truyền mang các bit, và mỗi bit tốn tiền. Alice có thể gửi cả tệp của cô, rồi Bob so sánh nó với tệp của anh. Cách này tốn một triệu bit. Có cách nào tốt hơn không? Hãy nghĩ về câu hỏi này trước khi đọc tiếp.

Nếu câu trả lời phải luôn đúng thì không có cách nào tốt hơn. @sec:fing-fingerprints chứng minh rằng mọi phương pháp tất định cần $n + 1$ bit, bit cuối cùng dành cho câu trả lời. Với các lựa chọn ngẫu nhiên, chi phí giảm từ một triệu bit xuống nhiều nhất $83$. Alice đọc tệp $a_1 a_2 \cdots a_n$ của cô như đa thức
$$ A(z) = a_1 z^{n-1} + a_2 z^{n-2} + \dots + a_{n-1} z + a_n , $$
và Bob đọc tệp của anh thành $B(z)$ theo cùng cách đó. Họ thỏa thuận trước một số nguyên tố $p$ với $n^2 < p \le 2n^2$. Alice chọn $r$ ngẫu nhiên đều từ $\{0, 1, \dots, p - 1\}$, rồi gửi $r$ và số dư của $A(r)$ theo môđun $p$. Bob nói “bằng nhau” nếu $B(r)$ có cùng số dư.

Nếu hai tệp bằng nhau, Bob luôn nói “bằng nhau”. Nếu chúng khác nhau thì $A - B$ là một đa thức khác không có bậc nhỏ hơn $n$ trên trường có $p$ phần tử, với ít hơn $n$ nghiệm. Vậy Bob nói sai “bằng nhau” với xác suất nhỏ hơn $n/p < 1/n$. Mỗi số nhỏ hơn $2 \cdot 10^{12} < 2^{41}$, nên cuộc trao đổi tốn nhiều nhất $83$ bit (@fig:fing-alice-bob).

Giá trị $A(r) \bmod p$ là một dấu vân tay của tệp theo nghĩa của D12, Chương 10: nó ngắn, và hai tệp khác nhau hiếm khi có cùng dấu vân tay. Cùng ý tưởng này cho các phép kiểm tra ngẫu nhiên nhanh cho ba câu hỏi khác. Để kiểm tra một tích ma trận $AB = C$, hãy nhân cả hai vế với một vectơ ngẫu nhiên (@sec:fing-freivalds). Để kiểm tra một công thức có tính ra đa thức không hay không, hãy tính giá trị của nó tại một điểm ngẫu nhiên theo môđun một số nguyên tố ngẫu nhiên (@sec:fing-pit). Để kiểm tra một đồ thị hai phía có cặp ghép hoàn hảo không, hãy tính một định thức tại một điểm ngẫu nhiên (@sec:fing-matching-test). Trong mỗi phép kiểm tra, một trong hai câu trả lời luôn đúng. Nếu phép kiểm tra tìm được một điểm mà tại đó hai vế khác nhau thì chúng không bằng nhau. Phép thử Miller-Rabin cho số nguyên tố trong T1, Chương 11 cũng có loại sai số một phía này [@rabin1980].

Phần cuối của chương tìm một cặp ghép hoàn hảo, chứ không chỉ quyết định rằng có một cặp ghép như vậy. @sec:fing-isolation chứng minh bổ đề cô lập: các trọng số ngẫu nhiên làm cho cặp ghép hoàn hảo nhẹ nhất là duy nhất với xác suất cao. @sec:fing-mvv dùng cặp ghép này để tìm chính nó bằng các định thức, mà một máy song song tính nhanh. @sec:fing-known nêu những gì đã biết về việc bỏ các lựa chọn ngẫu nhiên.

::: check chk:fing-opening

1. Với $n = 1000$, số nguyên tố $p$ nằm giữa $10^6$ và $2 \cdot 10^6$. Alice gửi bao nhiêu bit, và bạn được cận nào cho sai số?
2. Giao thức có thể nói “khác nhau” khi hai tệp bằng nhau không?
3. Vì sao điểm $r$ phải ngẫu nhiên? Điều gì hỏng nếu Alice luôn dùng $r = 2$?
:::
