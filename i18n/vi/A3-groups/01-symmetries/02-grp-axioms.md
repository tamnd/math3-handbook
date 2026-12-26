---
title: Các tiên đề
source: content/A3-groups/01-symmetries/02-grp-axioms.md
source_hash: "017fb66f"
translator: agent
reviewed_by: ""
---

Bốn quy tắc của bảng tam giác có nghĩa với mọi tập có một cách kết hợp hai phần tử. Mục này phát biểu chúng thành tiên đề, đưa ra các hệ quả đầu tiên, và chỉ ra rằng một tích nhiều thừa số không cần dấu ngoặc.

## Nhóm

::: definition def:grp-binary-operation (Phép toán hai ngôi)
Một **phép toán hai ngôi** trên một tập $G$ là một hàm $G \times G \to G$. Ta viết giá trị của nó tại cặp $(a, b)$ là $ab$, hay là $a \cdot b$, $a + b$ hoặc $a \circ b$ khi thông lệ dùng một ký hiệu khác.
:::

::: lean def:grp-binary-operation
:::

Một phép toán hai ngôi là một hàm trên tích Descartes của F1, nên nó cho đúng một giá trị với mỗi cặp có thứ tự, và giá trị đó nằm trong $G$. Phép cộng và phép nhân là các phép toán hai ngôi trên $\mathbb{Z}$, và phép hợp là một phép toán hai ngôi trên các phép đối xứng của một hình. Phép trừ là một phép toán hai ngôi trên $\mathbb{Z}$ nhưng không phải trên các số tự nhiên, vì $2 - 3$ không phải là một số tự nhiên. Phép chia không phải là một phép toán hai ngôi trên $\mathbb{Q}$, vì $1/0$ không có giá trị.

::: definition def:grp-group (Nhóm)
Một **nhóm** là một tập $G$ với một phép toán hai ngôi sao cho:

1. (tính kết hợp) $(ab)c = a(bc)$ với mọi $a, b, c$ trong $G$;
2. (phần tử đơn vị) có một phần tử $e$ trong $G$ với $ea = a = ae$ với mọi $a$ trong $G$;
3. (nghịch đảo) với mỗi $a$ trong $G$ có một phần tử $b$ trong $G$ với $ab = e = ba$.
:::

::: lean def:grp-group
:::

Tính đóng là một phần của định nghĩa phép toán hai ngôi: tích $ab$ nằm trong $G$. Khi bạn kiểm tra một tập với một phép toán có phải là một nhóm hay không, hãy kiểm tra tính đóng trước. Phần tử $e$ là [phần tử đơn vị]{.idx} của nhóm, và phần tử $b$ của quy tắc thứ ba là một [nghịch đảo]{.idx} của $a$.

::: definition def:grp-abelian (Nhóm abel)
Một nhóm $G$ là một **nhóm abel** nếu $ab = ba$ với mọi $a$ và $b$ trong $G$.
:::

::: lean def:grp-abelian
:::

Nhóm abel được đặt theo tên Niels Henrik Abel. Trong một nhóm abel ta thường viết phép toán là $a + b$, phần tử đơn vị là $0$ và nghịch đảo của $a$ là $-a$. Các số nguyên với phép cộng tạo thành một nhóm abel. Sáu phép đối xứng của một tam giác tạo thành một nhóm không abel, vì $rs \neq sr$.

::: definition def:grp-group-order (Cấp của nhóm)
**Cấp của nhóm** $G$ là số phần tử của nó, viết là $|G|$. Một nhóm là hữu hạn khi cấp của nó hữu hạn, và là vô hạn trong trường hợp ngược lại.
:::

::: lean def:grp-group-order
:::

Các phép đối xứng của một hình vuông tạo thành một nhóm cấp 8, của một tam giác một nhóm cấp 6, và của một bông tuyết một nhóm cấp 12. Các số nguyên với phép cộng tạo thành một nhóm vô hạn.

## Bảng của một nhóm hữu hạn

::: definition def:grp-cayley-table (Bảng Cayley)
Cho $G$ là một nhóm hữu hạn với các phần tử $g_1, \dots, g_n$. **Bảng Cayley** của $G$ là bảng vuông có $n$ hàng và $n$ cột mà phần tử ở hàng $i$ và cột $j$ là tích $g_i g_j$.
:::

::: lean def:grp-cayley-table
:::

@fig:grp-triangle-table là bảng Cayley của sáu phép đối xứng của một tam giác. Một bảng Cayley chứa toàn bộ nhóm: mọi tích đều đọc được từ nó. Trong phần sau ta chứng minh rằng mỗi phần tử xuất hiện đúng một lần trong mỗi hàng và một lần trong mỗi cột. Một bảng vuông có tính chất này là một [hình vuông Latinh]{.idx}. Tính kết hợp khó thấy hơn trong một bảng, vì nó liên hệ ba phần tử cùng lúc.

## Các hệ quả đầu tiên

::: proposition prop:grp-unique-identity (Phần tử đơn vị và nghịch đảo là duy nhất)
Một nhóm có đúng một phần tử đơn vị. Mỗi phần tử $a$ của một nhóm có đúng một nghịch đảo, viết là $a^{-1}$.
:::

::: proof
Cho $e$ và $e'$ đều là phần tử đơn vị. Khi đó $e = ee'$, vì $e'$ là một phần tử đơn vị, và $ee' = e'$, vì $e$ là một phần tử đơn vị. Vậy $e = e'$.

Cho $b$ và $c$ đều là nghịch đảo của $a$. Khi đó
$$ b = be = b(ac) = (ba)c = ec = c , $$
trong đó bước thứ ba là tính kết hợp.
:::

::: lean prop:grp-unique-identity
:::

Trong một nhóm abel viết theo phép $+$, nghịch đảo của $a$ là $-a$, và ta viết $a - b$ thay cho $a + (-b)$.

::: proposition prop:grp-cancellation (Luật giản ước)
Cho $a$, $b$, $c$ là các phần tử của một nhóm. Nếu $ab = ac$ thì $b = c$. Nếu $ba = ca$ thì $b = c$. Với mỗi $a$ và $b$, phương trình $ax = b$ có đúng một nghiệm $x = a^{-1}b$, và $ya = b$ có đúng một nghiệm $y = ba^{-1}$.
:::

::: proof
Nhân bên trái $ab = ac$ với $a^{-1}$: khi đó $a^{-1}(ab) = a^{-1}(ac)$, nên $(a^{-1}a)b = (a^{-1}a)c$ theo tính kết hợp, và $b = c$. Giản ước bên phải cũng vậy với $a^{-1}$ ở bên phải. Phần tử $x = a^{-1}b$ là nghiệm của $ax = b$, vì $a(a^{-1}b) = (aa^{-1})b = b$. Nếu $x'$ là một nghiệm khác thì $ax = ax'$, và $x = x'$ theo luật giản ước. Phương trình $ya = b$ cũng vậy, với hai vế đổi chỗ.
:::

::: lean prop:grp-cancellation
:::

Mệnh đề giải thích hình vuông Latinh. Hàng của $a$ trong bảng Cayley liệt kê các tích $ag$ với mọi $g$. Nếu hai trong số chúng bằng nhau, luật giản ước sẽ làm cho hai $g$ bằng nhau. Vậy $n$ phần tử của hàng là $n$ phần tử phân biệt, và mỗi phần tử xuất hiện một lần. Điều tương tự đúng cho các cột.

::: pitfall pit:grp-no-division
Đừng viết $b/a$ trong một nhóm không abel. Phương trình $ax = b$ có nghiệm $a^{-1}b$, và $ya = b$ có nghiệm $ba^{-1}$, và hai nghiệm này có thể khác nhau. Trong nhóm của tam giác, lấy $a = r$ và $b = s$. Khi đó $r^{-1}s = r^2 s$, còn $sr^{-1} = sr^2 = rs$.
:::

::: proposition prop:grp-inverse-of-product (Nghịch đảo của một tích)
Với các phần tử $a$ và $b$ của một nhóm, $(ab)^{-1} = b^{-1}a^{-1}$ và $(a^{-1})^{-1} = a$.
:::

::: proof
Ta kiểm tra rằng $b^{-1}a^{-1}$ là một nghịch đảo của $ab$:
$$ (ab)(b^{-1}a^{-1}) = a(bb^{-1})a^{-1} = aea^{-1} = e , $$
và tương tự $(b^{-1}a^{-1})(ab) = e$. Theo @prop:grp-unique-identity nó là nghịch đảo. Các đẳng thức $a^{-1}a = e = aa^{-1}$ nói rằng $a$ là một nghịch đảo của $a^{-1}$, nên $(a^{-1})^{-1} = a$.
:::

::: lean prop:grp-inverse-of-product
:::

Thứ tự các thừa số bị đảo ngược, như với tất và giày: bạn đi tất trước và đi giày sau, và bạn cởi giày trước. Với các hàm, đây là quy tắc của F1 cho hàm ngược của một hàm hợp (@prop:fun-inverse-composite).

## Tích của nhiều thừa số

Tính kết hợp nói về ba thừa số. Với bốn thừa số có năm cách đặt dấu ngoặc:
$$ ((ab)c)d, \quad (a(bc))d, \quad (ab)(cd), \quad a((bc)d), \quad a(b(cd)) . $$
Hai lần dùng tính kết hợp biến mỗi cách thành mọi cách khác. Với $n$ thừa số, ta muốn có cùng kết quả mà không phải kiểm tra từng trường hợp. Định nghĩa [tích chuẩn]{.idx} của $a_1, \dots, a_n$ bởi
$$ [a_1] = a_1, \qquad [a_1 a_2 \cdots a_n] = a_1 [a_2 \cdots a_n] \quad (n \geq 2) , $$
sao cho $[abcd] = a(b(cd))$.

::: proposition prop:grp-general-associativity (Tính kết hợp tổng quát)
Trong một tập với một phép toán hai ngôi có tính kết hợp, mọi cách đặt dấu ngoặc trong một tích $a_1 a_2 \cdots a_n$ đều cho tích chuẩn $[a_1 a_2 \cdots a_n]$.
:::

::: proof
Trước hết ta chứng minh, bằng quy nạp theo $k \geq 1$, rằng
$$ [a_1 \cdots a_k][a_{k+1} \cdots a_n] = [a_1 \cdots a_n] \quad \text{với mọi } n > k \text{ và mọi } a_i . $$ {#eq:grp-split}
Với $k = 1$ đây là định nghĩa. Với $k \geq 2$,
$$ [a_1 \cdots a_k][a_{k+1} \cdots a_n] = (a_1 [a_2 \cdots a_k])[a_{k+1} \cdots a_n] = a_1 ([a_2 \cdots a_k][a_{k+1} \cdots a_n]) , $$
theo định nghĩa và tính kết hợp. Theo trường hợp $k - 1$, áp dụng cho $n - 1$ thừa số $a_2, \dots, a_n$, ngoặc cuối cùng là $[a_2 \cdots a_n]$, và $a_1 [a_2 \cdots a_n] = [a_1 \cdots a_n]$.

Bây giờ ta chứng minh mệnh đề bằng quy nạp mạnh theo $n$ (@thm:strong-induction). Với $n \leq 2$ chỉ có một cách đặt dấu ngoặc. Với $n \geq 3$, một tích có đặt ngoặc có một phép nhân ngoài cùng, nên nó là $XY$, trong đó $X$ là một tích có đặt ngoặc của $a_1, \dots, a_k$ và $Y$ là một tích có đặt ngoặc của $a_{k+1}, \dots, a_n$ với một $k$ nào đó thỏa $1 \leq k < n$. Cả hai đều có ít hơn $n$ thừa số, nên theo giả thiết quy nạp $X = [a_1 \cdots a_k]$ và $Y = [a_{k+1} \cdots a_n]$. Theo @eq:grp-split, $XY = [a_1 \cdots a_n]$.
:::

::: lean prop:grp-general-associativity
:::

Từ nay ta viết các tích nhiều thừa số mà không có dấu ngoặc. Thứ tự các thừa số vẫn quan trọng, trừ khi nhóm là abel. Trong một nhóm abel, một tích $n$ thừa số cũng không phụ thuộc vào thứ tự của chúng: mọi thứ tự đều đạt được bằng cách đổi chỗ hai thừa số đứng cạnh nhau, và mỗi lần đổi chỗ giữ nguyên tích.

::: example ex:grp-not-a-group (Các tập không phải là nhóm)
Các số tự nhiên với phép cộng có phần tử đơn vị $0$, nhưng $1$ không có nghịch đảo. Các số nguyên với phép trừ không có tính kết hợp: $(1 - 1) - 1 = -1$, còn $1 - (1 - 1) = 1$. Các số nguyên với phép nhân có phần tử đơn vị $1$, nhưng $2$ không có nghịch đảo trong $\mathbb{Z}$. Các số nguyên lẻ với phép cộng không có tính đóng, vì $1 + 1 = 2$.
:::

::: check chk:grp-axioms
1. Tập $\{1, -1\}$ với phép nhân có phải là một nhóm không? Hãy viết bảng Cayley của nó.
2. Quy tắc nào trong bốn quy tắc (tính đóng, tính kết hợp, phần tử đơn vị, nghịch đảo) không đúng với các số thực với phép nhân?
3. Trong một nhóm, hãy giải $axb = c$ theo $x$.
:::
