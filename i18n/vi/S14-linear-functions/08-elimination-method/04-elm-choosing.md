---
title: Chọn phương pháp, và các câu chuyện
source: content/S14-linear-functions/08-elimination-method/04-elm-choosing.md
source_hash: "0e2ab866"
translator: agent
reviewed_by: ""
---

Bây giờ ta có ba phương pháp cho một hệ hai phương trình bậc nhất: đồ thị, phương pháp thế và phương pháp cộng đại số. Đồ thị cho thấy ý nghĩa, nhưng có thể chỉ cho một ước lượng. Phương pháp thế ngắn khi một phương trình đã cho sẵn một ẩn, chẳng hạn $y = 3x - 4$. Phương pháp cộng đại số ngắn khi các hệ số của một ẩn bằng nhau hoặc đối nhau, hoặc trở nên như vậy sau một phép nhân nhỏ. Mọi phương pháp chính xác đều cho cùng một đáp số, vì mỗi bước đều giữ nguyên các nghiệm.

## Một hệ có các hệ số đổi chỗ

Một số hệ có một quy luật mà phương pháp cộng đại số tận dụng tốt. Trong hệ $2x + 3y = 7$, $3x + 2y = 8$, các hệ số 2 và 3 đổi chỗ cho nhau. Cộng hai phương trình: $5x + 5y = 15$, nên $x + y = 3$. Trừ phương trình thứ nhất khỏi phương trình thứ hai: $x - y = 1$. Khi đó $x = 2$ và $y = 1$.

::: proposition prop:elm-swap (Các hệ số đổi chỗ)
Cho $a$, $b$, $c$ và $d$ là các số với $a + b \neq 0$ và $a - b \neq 0$. Viết $s = \frac{c + d}{a + b}$ và $t = \frac{c - d}{a - b}$. Hệ $ax + by = c$, $bx + ay = d$ có đúng một nghiệm:
$$x = \frac{s + t}{2}, \qquad y = \frac{s - t}{2}.$$
:::

::: proof
Cho $(x, y)$ là một nghiệm. Cộng hai phương trình: $(a + b)x + (a + b)y = c + d$, nên $x + y = s$. Trừ phương trình thứ hai khỏi phương trình thứ nhất: $(a - b)x - (a - b)y = c - d$, nên $x - y = t$. Cộng và trừ hai phương trình này: $2x = s + t$ và $2y = s - t$. Vậy một nghiệm chỉ có thể là cặp số trong mệnh đề.

Bây giờ kiểm tra cặp này. Nó có $x + y = s$ và $x - y = t$. Khi đó
$$ax + by = \frac{(a + b)(x + y) + (a - b)(x - y)}{2} = \frac{(c + d) + (c - d)}{2} = c.$$
Tương tự, $bx + ay = \frac{(a + b)s - (a - b)t}{2} = \frac{(c + d) - (c - d)}{2} = d$. Vậy cặp này là một nghiệm.
:::

## Các câu chuyện

::: example ex:elm-shop (Vở và bút)
Lan trả 26 cho ba quyển vở và hai cây bút. Bao trả 32 cho hai quyển vở và năm cây bút. Tìm giá của một quyển vở và của một cây bút.

Bước 1. Gọi giá một quyển vở là $n$ và giá một cây bút là $p$. Khi đó $3n + 2p = 26$ và $2n + 5p = 32$. Không có hệ số nào là 1, nên ta dùng phương pháp cộng đại số. Nhân phương trình thứ nhất với 2 và phương trình thứ hai với 3: $6n + 4p = 52$ và $6n + 15p = 96$.

Bước 2. Trừ phương trình thứ nhất khỏi phương trình thứ hai: $11p = 44$.

Bước 3. Vậy $p = 4$.

Bước 4. Khi đó $3n + 8 = 26$, nên $n = 6$.

Thử lại: $18 + 8 = 26$ và $12 + 20 = 32$. Một quyển vở giá 6 và một cây bút giá 4.
:::

Một chiếc thuyền trên sông đi xuôi dòng nhanh hơn đi ngược dòng, vì nước đẩy nó đi. @fig:elm-boat cho thấy hai vận tốc.

::: figure fig:elm-boat {fig=s14-elm-boat width=0.7}
Một chiếc thuyền có vận tốc $b$ km/h khi nước yên lặng, trên một con sông có dòng nước chảy với vận tốc $c$ km/h. Khi xuôi dòng, vận tốc của thuyền là $b + c$, và khi ngược dòng là $b - c$.
:::

::: example ex:elm-boat (Chiếc thuyền)
Một chiếc thuyền đi xuôi dòng 24 km trong 2 giờ, và quay về ngược dòng 24 km trong 3 giờ. Tìm vận tốc của thuyền khi nước yên lặng và vận tốc của dòng nước.

Bước 1. Gọi vận tốc của thuyền khi nước yên lặng là $b$ km/h, và vận tốc của dòng nước là $c$ km/h. Khi xuôi dòng, vận tốc là $24 \div 2 = 12$ km/h, và khi ngược dòng là $24 \div 3 = 8$ km/h. Vậy $b + c = 12$ và $b - c = 8$.

Bước 2. Cộng: $2b = 20$.

Bước 3. Vậy $b = 10$.

Bước 4. Khi đó $10 + c = 12$, nên $c = 2$.

Thử lại: $10 + 2 = 12$ và $10 - 2 = 8$. Thuyền đi 10 km/h khi nước yên lặng, và dòng nước chảy 2 km/h.
:::

::: example ex:elm-same-fact (Một phản ví dụ: một dữ kiện nói hai lần)
Hai cây bút mực và bốn cây bút chì giá 10. Một cây bút mực và hai cây bút chì giá 5. Phương pháp cộng đại số cho $0 = 0$: dữ kiện thứ hai là dữ kiện thứ nhất chia cho 2. Câu chuyện có nhiều đáp số, chẳng hạn bút mực giá 3 và bút chì giá 1, hoặc bút mực giá 1 và bút chì giá 2. Một câu chuyện cần hai dữ kiện khác nhau để có đúng một đáp số.
:::

::: pitfall pit:elm-speed (Quãng đường không phải là vận tốc)
Trong @ex:elm-boat, Tuan viết $b + c = 24$ và $b - c = 24$. Nhưng 24 là một quãng đường, không phải một vận tốc. Bạn ấy được $c = 0$, tức là dòng sông không chảy, trái với câu chuyện. Trước hết hãy đổi mỗi cặp quãng đường và thời gian thành một vận tốc: $24 \div 2 = 12$ và $24 \div 3 = 8$. Kiểm tra rằng mỗi phương trình có cùng một đơn vị ở cả hai vế.
:::

::: check chk:elm-choosing
1. Chọn một phương pháp, và giải hệ $y = 2x - 1$, $3x + 2y = 12$.
2. Dùng @prop:elm-swap để giải hệ $5x + 4y = 22$, $4x + 5y = 23$.
3. Một chiếc máy bay bay 600 km xuôi gió trong 2 giờ, và 600 km ngược gió trong 3 giờ. Tìm vận tốc của máy bay khi không có gió và vận tốc của gió.
4. Hai quả táo và ba quả lê giá 19. Ba quả táo và hai quả lê giá 21. Tìm giá của mỗi loại quả.
:::
