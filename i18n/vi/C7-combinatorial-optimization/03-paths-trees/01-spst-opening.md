---
title: "Dây và đinh ghim"
source: content/C7-combinatorial-optimization/03-paths-trees/01-spst-opening.md
source_hash: "c7961f73"
translator: agent
reviewed_by: ""
---

## Treo tấm lưới

Hãy lấy bản đồ của @sec:gopt-opening với mười hai con đường của nó. Buộc các sợi dây thành lưới, ghim nút A bằng một chiếc đinh, và để mọi thứ khác treo xuống. Mỗi nút treo ở độ sâu nào bên dưới A? Hãy thử với D trước khi đọc tiếp.

Một nút rơi xuống cho đến khi có một sợi dây giữ nó lại. Nút B treo trên dây AB, ở độ sâu 5. Nút D có thể treo trên CD, trên DE hoặc trên DG. Dây CD giữ nó ở độ sâu $6 + 5 = 11$, còn hai dây kia chùng. Sau đây là tất cả các độ sâu.

| nút | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| độ sâu khi treo từ A | 0 | 5 | 6 | 11 | 9 | 11 | 15 | 5 |

Đó chính là các khoảng cách từ A trên bản đồ. Có hai lý do, mỗi lý do cho một bất đẳng thức.

*Không nút nào sâu hơn khoảng cách của nó.* Lấy một đường đi bất kỳ từ A đến một nút $v$. Mỗi sợi dây trên đó nối hai nút có độ sâu chênh nhau nhiều nhất bằng độ dài của dây. Vậy độ sâu của $v$ nhiều nhất bằng độ dài của đường đi.

*Không nút nào cao hơn khoảng cách của nó.* Một nút $v$ treo tự do có một sợi dây căng đi thẳng lên một nút cao hơn. Từ nút đó lại có một sợi dây căng đi lên, và cứ thế cho đến chiếc đinh ở A. Đó là một đường đi từ A đến $v$, và độ dài của nó đúng bằng độ sâu của $v$.

Lập luận thứ hai còn tìm ra một đường đi ngắn nhất đến mỗi nút: cứ lần theo các dây căng đi lên. Từ G, ta leo qua D và C đến A.

## Kéo hai nút ra xa nhau

Bây giờ ta chỉ quan tâm đến đường đi từ A đến G. Hãy quên trọng lực đi, và cho mỗi nút $v$ một số $\pi(v)$, độ sâu của nó. Các số này phải thỏa điều gì? Sợi dây giữa $u$ và $v$ có độ dài $\ell_{uv}$ cho phép độ chênh nhiều nhất là
$$ \lvert \pi(u) - \pi(v) \rvert \le \ell_{uv} \quad \text{với mỗi con đường } uv . $$ {#eq:spst-strings}

Dù lấy những số nào có tính chất này, mỗi đường đi từ A đến G đều dài ít nhất $\pi(G) - \pi(A)$. Để thấy điều này với đường đi A, B, E, D, G, hãy cộng bốn độ chênh:
$$ \pi(G) - \pi(A) = (\pi(B) - \pi(A)) + (\pi(E) - \pi(B)) + (\pi(D) - \pi(E)) + (\pi(G) - \pi(D)) \le 5 + 4 + 4 + 4 = 17 . $$
Đường đi A, C, D, G cho cận $6 + 5 + 4 = 15$. Vậy không ai có thể kéo A và G cách nhau quá 15. Bảng ở trên có $\pi(G) - \pi(A) = 15$. Một đường đi và một danh sách độ sâu có cùng một con số, nên mỗi bên đều là tốt nhất trong loại của mình.

Đó là một bài toán thứ hai bên cạnh bài toán thứ nhất. Bài toán thứ nhất hỏi đường đi ngắn nhất. Bài toán thứ hai hỏi độ chênh $\pi(G) - \pi(A)$ lớn nhất với điều kiện @eq:spst-strings. *Mỗi nghiệm của bài toán thứ hai là một chứng minh cho bài toán thứ nhất.* Một người bạn không tin chương trình của bạn chỉ cần tám con số. Cô ấy kiểm tra mười hai bất đẳng thức và một phép trừ.

## Nhiều danh sách độ sâu

Danh sách này không duy nhất. Nếu A và G cách nhau 15, các nút trên đường đi căng A, C, D, G không còn chút tự do nào. Các nút khác thì còn. Sau đây là ba danh sách, và cả ba đều chứng minh con số 15.

| nút | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sâu nhất | 0 | 5 | 6 | 11 | 9 | 11 | 15 | 5 |
| cao nhất | 0 | 3 | 6 | 11 | 7 | 9 | 15 | 3 |
| ở giữa | 0 | 4 | 6 | 11 | 8 | 10 | 15 | 4 |

Danh sách thứ nhất gồm các khoảng cách từ A. Trong danh sách thứ hai, độ sâu của một nút là 15 trừ đi khoảng cách từ nó đến G. Đó là hai hình của @fig:spst-opening. Danh sách thứ ba là trung bình của hai danh sách kia. Trung bình của hai danh sách thỏa @eq:spst-strings lại thỏa @eq:spst-strings, vì các bất đẳng thức này tuyến tính.

Trong danh sách thứ nhất dây CF căng, còn trong danh sách thứ hai nó chùng. Một dây căng chỉ nằm trên một đường đi ngắn nhất nếu từ nó ta có thể đi tiếp theo các dây căng đến cả hai đầu. Đường đi phải căng suốt từ A đến G. Trong hình bên trái của @fig:spst-opening, đường đi A, B, E căng, rồi nó dừng lại, vì dây DE chùng.

::: pitfall pit:spst-loose-way (Căng ở một chỗ là chưa đủ)
Một dây căng không nhất thiết nằm trên một đường đi ngắn nhất từ A đến G. Chính các dây chùng mới cho thông tin chắc chắn. Nếu một danh sách độ sâu chứng minh con số tốt nhất và một dây chùng trong danh sách đó, thì không đường đi ngắn nhất nào dùng dây này.
:::

Bản đồ có những con đường đi được theo cả hai chiều. Với một con đường một chiều từ $u$ đến $v$, chỉ còn lại một bất đẳng thức, $\pi(v) - \pi(u) \le \ell_{uv}$. Con đường đó không nói gì về các đường đi từ $v$ đến $u$. Không có sợi dây nào như thế. Nhưng lập luận với tổng các độ chênh vẫn đúng, và nó đúng ngay cả với độ dài âm. Mục sau đi theo hướng này.

::: check chk:spst-opening
1. Con đường CD bị kéo dài và bây giờ dài 7 km. G treo ở độ sâu nào bên dưới A? Có bao nhiêu đường đi ngắn nhất từ A đến G?
2. Có người đưa cho bạn danh sách $\pi = (0, 4, 5, 9, 8, 10, 13, 4)$ cho các nút từ A đến H của bản đồ. Danh sách này có được phép không? Nó chứng minh điều gì?
3. Mọi sợi dây của tấm lưới bị cắt còn một nửa độ dài. Các độ sâu và các dây căng thay đổi ra sao?
:::
