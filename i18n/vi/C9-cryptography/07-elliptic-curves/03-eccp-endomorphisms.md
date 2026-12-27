---
title: "Tính bội nhanh hơn"
source: content/C9-cryptography/07-elliptic-curves/03-eccp-endomorphisms.md
source_hash: "f2d3209c"
translator: agent
reviewed_by: ""
---

Mỗi cuộc trao đổi khóa và mỗi chữ ký trên một đường cong đều tính một bội $kP$ với một số vô hướng $k$ khoảng 256 bit. T4, Chương 7 đưa ra các phương pháp cơ bản: phương pháp nhân đôi và cộng (@alg:eccr-double-add), chữ số có dấu (@eq:eccr-naf), tọa độ không cần phép chia và thang Montgomery (@alg:eccr-ladder). Phương pháp nhân đôi và cộng làm khoảng 255 phép nhân đôi, và một phép cộng cho mỗi chữ số khác không. Mục này loại bỏ phần lớn các phép cộng bằng cửa sổ, rồi loại bỏ một nửa số phép nhân đôi bằng một tự đồng cấu của đường cong.

## Cửa sổ

Các chữ số nhị phân của $k$ được xử lý lần lượt từng chữ số một, và mỗi chữ số 1 tốn một phép cộng. Một cửa sổ gộp $w$ chữ số lại với nhau. Viết $k$ trong cơ số $2^w$, với các chữ số $c_j \in \{0, 1, \dots, 2^w - 1\}$. Trước hết tính một bảng các điểm $P, 2P, \dots, (2^w - 1)P$, với $2^w - 2$ phép cộng. Sau đó đi qua các chữ số từ trái sang phải: làm $w$ phép nhân đôi, và cộng điểm $c_jP$ lấy từ bảng nếu $c_j \ne 0$. Với một số vô hướng $L$ bit, cách này tốn khoảng $L$ phép nhân đôi và $L/w$ phép cộng, chưa kể chi phí tính bảng.

Chữ số có dấu làm cho bảng nhỏ hơn. Dạng cửa sổ với độ rộng $w \ge 2$ lấy các chữ số từ phải sang trái, như trong @eq:eccr-naf:
$$ d = \begin{cases} 0 , & n \text{ chẵn} , \\ n \operatorname{mods} 2^w , & n \text{ lẻ} , \end{cases} \qquad n \leftarrow \frac{n - d}{2} , $$ {#eq:eccp-wnaf}
trong đó $n \operatorname{mods} 2^w$ là số dư của $n$ modulo $2^w$ trong khoảng $(-2^{w-1}, 2^{w-1})$. Với $w = 2$, đây là dạng không kề của T4. Mỗi chữ số khác không đều lẻ, với $|d| < 2^{w-1}$. Vậy bảng chỉ chứa $P, 3P, 5P, \dots, (2^{w-1} - 1)P$, tức là $2^{w-2}$ điểm, và một chữ số âm trừ đi một điểm của bảng, vì phép lấy đối $-(x, y) = (x, -y)$ không tốn gì. Sau một chữ số khác không, số $n - d$ chia hết cho $2^w$, nên $w - 1$ chữ số tiếp theo bằng 0. Chẳng hạn, $w = 3$ cho $1000 = 2^{10} - 3 \cdot 2^3$: hai chữ số khác không thay cho sáu chữ số 1.

Mật độ của các chữ số khác không được suy ra như trong T4. Sau một chữ số khác không là $w - 1$ chữ số buộc phải bằng 0. Tại mỗi vị trí sau đó, với một số vô hướng ngẫu nhiên, chữ số nhận giá trị khác 0 với xác suất $1/2$, nên trung bình có thêm một chữ số 0 trước chữ số khác không tiếp theo. Một chữ số khác không cùng các chữ số 0 đi sau nó chiếm trung bình $w + 1$ vị trí, nên một số vô hướng $L$ bit có khoảng $L/(w + 1)$ chữ số khác không. Bảng dưới đây cho các chi phí mà một chương trình đã đo, là giá trị trung bình trên 20000 số vô hướng ngẫu nhiên modulo cấp $n$ của nhóm của secp256k1. Cột “phép cộng” tính cả bảng.

| phương pháp | phép nhân đôi | phép cộng |
| --- | --- | --- |
| chữ số nhị phân | 254.0 | 127.1 |
| chữ số có dấu, $w = 2$ | 254.7 | 84.8 |
| cửa sổ 4 chữ số | 251.7 | 73.0 |
| cửa sổ có dấu, $w = 4$ | 253.8 | 54.6 |
| cửa sổ có dấu, $w = 5$ | 253.3 | 50.1 |
| cửa sổ có dấu, $w = 6$ | 252.9 | 52.0 |
| hai nửa, cửa sổ có dấu, $w = 5$ | 125.5 | 50.2 |

Với $w = 6$, bảng tốn nhiều hơn số phép cộng tiết kiệm được, nên $w = 5$ là tốt nhất ở cỡ này. Hàng cuối đến từ tự đồng cấu dưới đây. Cửa sổ có dấu đặt các phép cộng tại những vị trí phụ thuộc vào $k$, nên chúng hợp với một số vô hướng công khai, như khi kiểm tra một chữ ký. Với một số vô hướng bí mật, cách sửa thường dùng là viết lại $k$ bằng một dãy chữ số khác sao cho mọi cửa sổ đều có một chữ số khác không. Khi đó mọi cửa sổ đều làm một phép cộng, và chương trình đọc bảng bằng một lượt đi qua mọi phần tử của bảng, để địa chỉ của lần truy cập không cho biết chữ số.

## Một tự đồng cấu tác động như một số vô hướng

Các phép nhân đôi vẫn còn: khoảng $L$ phép cho mọi phương pháp ở trên. Số phép nhân đôi chỉ giảm nếu số vô hướng ngắn đi. Đường cong secp256k1 của SEC 2 có một tính đối xứng bổ sung làm được việc này [@secg2010, Mục 2.1 và 2.4.1]. Đó là đường cong
$$ y^2 = x^3 + 7 \quad \text{trên } \mathbb{F}_p , \qquad p = 2^{256} - 2^{32} - 977 , $$
với điểm cơ sở $G$ có cấp nguyên tố $n$ = `0xffffffff ffffffff ffffffff fffffffe baaedce6 af48a03b bfd25e8c d0364141` và đối thừa số 1. Vì $p \equiv 1 \pmod 3$, nhóm $\mathbb{F}_p^\times$ có cấp $p - 1$ có một phần tử $\beta$ cấp 3. Khi đó $(\beta x)^3 = x^3$, và ánh xạ $(x, y) \mapsto (\beta x, y)$ biến đường cong thành chính nó.

::: proposition prop:eccp-glv (Một tự đồng cấu của $y^2 = x^3 + b$)
Cho $p > 3$ là một số nguyên tố với $p \equiv 1 \pmod 3$, cho $b \in \mathbb{F}_p^\times$, và cho $E : y^2 = x^3 + b$. Cho $\beta \in \mathbb{F}_p$ có cấp 3, và đặt $\phi(O) = O$ và $\phi(x, y) = (\beta x, y)$.

1. Ánh xạ $\phi$ là một tự đẳng cấu của nhóm $E(\mathbb{F}_p)$, và $\phi(\phi(Q)) + \phi(Q) + Q = O$ với mọi $Q$.
2. Cho $n > 3$ là một số nguyên tố sao cho $n$ chia hết $\# E(\mathbb{F}_p)$ còn $n^2$ thì không, và cho $G$ có cấp $n$. Khi đó có một số nguyên $\lambda$ với $\lambda^2 + \lambda + 1 \equiv 0 \pmod n$ và $\phi(Q) = \lambda Q$ với mọi $Q$ trong nhóm sinh bởi $G$.
3. Với mọi số nguyên $k$, có các số nguyên $k_1, k_2$ với $k \equiv k_1 + k_2 \lambda \pmod n$ và $|k_1|, |k_2| \le \sqrt{2n}$. Khi đó $kQ = k_1 Q + k_2\, \phi(Q)$ với mọi $Q$ trong nhóm sinh bởi $G$.
:::

::: proof
Ta chứng minh các phần 1 và 2; phần 3 là @exr:eccp-glv-proof.

Phần 1. Ánh xạ $\phi$ là một song ánh của $E(\mathbb{F}_p)$, với ánh xạ ngược $(x, y) \mapsto (\beta^2 x, y)$. Ánh xạ $\phi$ giữ nguyên $O$, và biến $-Q = (x, -y)$ thành $-\phi(Q)$. Ta so sánh $\phi$ với các công thức @eq:glaw-short-add của @prop:glaw-formulas. Cho $Q_1 = (x_1, y_1)$ và $Q_2 = (x_2, y_2)$ với $Q_1 \ne -Q_2$, và gọi $\lambda_0$ là hệ số góc của dây cung hoặc của tiếp tuyến; khi đó $Q_1 + Q_2 = (x_3, y_3)$ với $x_3 = \lambda_0^2 - x_1 - x_2$ và $y_3 = \lambda_0(x_1 - x_3) - y_1$. Với $\phi(Q_1)$ và $\phi(Q_2)$, hệ số góc của dây cung là $(y_2 - y_1)/(\beta x_2 - \beta x_1) = \lambda_0/\beta$, và hệ số góc của tiếp tuyến cũng là $3\beta^2 x_1^2/(2y_1) = \beta^2 \lambda_0 = \lambda_0/\beta$. Vậy tổng $\phi(Q_1) + \phi(Q_2)$ có tọa độ thứ nhất
$$ \frac{\lambda_0^2}{\beta^2} - \beta x_1 - \beta x_2 = \beta(\lambda_0^2 - x_1 - x_2) = \beta x_3 , $$
vì $1/\beta^2 = \beta$. Tọa độ thứ hai của tổng là $(\lambda_0/\beta)(\beta x_1 - \beta x_3) - y_1 = y_3$. Vậy $\phi(Q_1) + \phi(Q_2) = \phi(Q_1 + Q_2)$, và cùng với các trường hợp của $O$ và của $Q_1 = -Q_2$, điều này cho thấy $\phi$ là một đồng cấu.

Với khẳng định thứ hai, cho $Q = (x, y)$. Đường thẳng nằm ngang $Y = y$ cắt $E$ tại các điểm có $X^3 = y^2 - b$. Nếu $x \ne 0$, ba nghiệm là $x$, $\beta x$ và $\beta^2 x$, nên đường thẳng cắt $E$ tại $Q$, $\phi(Q)$ và $\phi(\phi(Q))$, và tổng của ba điểm này là $O$ theo cách dựng dây cung của luật nhóm. Nếu $x = 0$, nghiệm 0 là nghiệm bội ba, nên đường thẳng cắt $E$ tại $Q$ ba lần, và khi đó $3Q = O$; đây chính là khẳng định, vì $\phi(Q) = Q$.

Phần 2. Gọi $H$ là nhóm sinh bởi $G$. Vì $n$ chia hết $\# E(\mathbb{F}_p)$ đúng một lần, $H$ là nhóm con duy nhất có cấp $n$: hai nhóm con như vậy sẽ sinh ra một nhóm con có cấp chia hết cho $n^2$. Điểm $\phi(G)$ có cấp $n$, vì $\phi$ là một tự đẳng cấu, nên $\phi(G) \in H$ và $\phi(G) = \lambda G$ với một số nguyên $\lambda$ nào đó. Với $Q = jG$, ta được $\phi(Q) = j\phi(G) = \lambda Q$. Phần 1 với $Q = G$ cho $(\lambda^2 + \lambda + 1)G = O$, nên $n$ chia hết $\lambda^2 + \lambda + 1$.

Với phần 3, giả sử khẳng định thứ nhất đúng. Vì $\phi(Q) = \lambda Q$, ta được $k_1 Q + k_2 \phi(Q) = (k_1 + k_2 \lambda)Q = kQ$, vì $nQ = O$.
:::

Lợi ích như sau. Hai nửa $k_1$ và $k_2$ có khoảng một nửa số bit của $k$, và hai bội được tính trong cùng một vòng lặp. Ở mỗi bước, chương trình nhân đôi một lần và cộng $Q$, $\phi(Q)$ hoặc tổng của hai điểm đó, hoặc cộng một điểm từ mỗi bảng trong hai bảng cửa sổ có dấu. Bảng cho $\phi(Q)$ không tốn phép cộng nào, vì ảnh qua $\phi$ của một điểm của bảng cho $Q$ chỉ tốn một phép nhân với $\beta$. Vậy số phép nhân đôi giảm còn khoảng một nửa, và đây là hàng cuối của bảng ở trên. Gallant, Lambert và Vanstone đã đưa ra phương pháp này năm 2001 [@gallant2001].

Các nửa đến từ một cơ sở của dàn
$$ \Lambda = \{ (a, b) \in \mathbb{Z}^2 : a + b\lambda \equiv 0 \pmod n \} . $$
Ánh xạ $(a, b) \mapsto a + b\lambda \bmod n$ là toàn ánh lên $\mathbb{Z}/n$, nên $\Lambda$ có chỉ số $n$ trong $\mathbb{Z}^2$. Cho $v_1, v_2$ là một cơ sở gồm các vectơ ngắn. Viết $(k, 0) = c_1 v_1 + c_2 v_2$ với các số hữu tỉ $c_1, c_2$, làm tròn chúng tới số nguyên gần nhất, và đặt $(k_1, k_2) = (k, 0) - c_1 v_1 - c_2 v_2$. Khi đó $k_1 + k_2 \lambda \equiv k$, vì $v_1, v_2 \in \Lambda$, và theo bất đẳng thức tam giác, vectơ $(k_1, k_2)$ có độ dài không vượt quá $(|v_1| + |v_2|)/2$, vì mỗi sai số làm tròn không vượt quá $1/2$.

::: example ex:eccp-glv-toy (Hai nửa trên một đường cong nhỏ)
Đường cong $y^2 = x^3 + 10$ trên $\mathbb{F}_{1033}$ có 1039 điểm, và 1039 là số nguyên tố. Ở đây $1033 \equiv 1 \pmod 3$, và $\beta = 195$ có cấp 3. Với $G = (2, 179)$, một chương trình tìm được $140G = (390, 179) = \phi(G)$, nên $\lambda = 140$. Thật vậy, $140^2 + 140 + 1 = 19741 = 19 \cdot 1039$. Các vectơ $v_1 = (22, -15)$ và $v_2 = (15, 37)$ nằm trong $\Lambda$, vì $22 - 15 \cdot 140 = -2 \cdot 1039$ và $15 + 37 \cdot 140 = 5 \cdot 1039$, và định thức của hai vectơ là $22 \cdot 37 + 15 \cdot 15 = 1039$, nên hai vectơ này là một cơ sở. Độ dài $\sqrt{709}$ và $\sqrt{1594}$ của hai vectơ nhỏ hơn $\sqrt{2 \cdot 1039} \approx 45.6$. Với $k = 1000$, giải $(1000, 0) = c_1 v_1 + c_2 v_2$ ta được $c_1 = 37000/1039 \approx 35.6$ và $c_2 = 15000/1039 \approx 14.4$. Làm tròn thành 36 và 14 ta được
$$ (k_1, k_2) = (1000, 0) - 36(22, -15) - 14(15, 37) = (-2, 22) , $$
và $1000G = -2G + 22\,\phi(G)$, điều mà chương trình xác nhận. Số vô hướng 1000 có 10 bit, còn các nửa có nhiều nhất là 5 bit.
:::

Trên secp256k1, chương trình tìm được
$$ \beta = \texttt{0x7ae96a2b 657c0710 6e64479e ac3434e9 9cf04975 12f58995 c1396c28 719501ee} , $$
$$ \lambda = \texttt{0x5363ad4c c05c30e0 a5261c02 8812645a 122e22ea 20816678 df02967c 1b23bd72} , $$
với $\lambda G = (\beta x_G, y_G)$, và một cơ sở của $\Lambda$ với các thành phần từ 126 đến 129 bit. Trên 1000 số vô hướng ngẫu nhiên, các nửa có nhiều nhất là 128 bit, phù hợp với $\sqrt{2n} \approx 2^{128.5}$. Phép phân tích rất ngắn:

```go file=examples/C9/curves/glv.go region=decompose
// roundDiv is the integer nearest to a/b, for b > 0.
func roundDiv(a, b *big.Int) *big.Int {
    t := new(big.Int).Lsh(a, 1)
    t.Add(t, b)
    return t.Div(t, new(big.Int).Lsh(b, 1)) // floor((2a + b) / 2b)
}

// Decompose writes k = k1 + k2 Lambda mod N with short k1, k2: it solves
// (k, 0) = c1 V1 + c2 V2 over the rationals, rounds c1 and c2, and returns
// (k, 0) - c1 V1 - c2 V2, a lattice translate of (k, 0).
func (E BigCurve) Decompose(k *big.Int) (k1, k2 *big.Int) {
    v1, v2 := E.V1, E.V2
    det := new(big.Int).Mul(v1[0], v2[1])
    det.Sub(det, new(big.Int).Mul(v1[1], v2[0])) // det = N
    c1 := roundDiv(new(big.Int).Mul(k, v2[1]), det)
    c2 := roundDiv(new(big.Int).Neg(new(big.Int).Mul(k, v1[1])), det)
    k1 = new(big.Int).Sub(k, new(big.Int).Mul(c1, v1[0]))
    k1.Sub(k1, new(big.Int).Mul(c2, v2[0]))
    k2 = new(big.Int).Neg(new(big.Int).Mul(c1, v1[1]))
    k2.Sub(k2, new(big.Int).Mul(c2, v2[1]))
    return k1, k2
}
```

Phương pháp này cần một tự đồng cấu rẻ và không phải là phép nhân với một số nguyên nhỏ. Các đường cong dạng $y^2 = x^3 + b$ với $p \equiv 1 \pmod 3$, và $y^2 = x^3 + ax$ với $p \equiv 1 \pmod 4$ và $\phi(x, y) = (-x, iy)$, đều có một tự đồng cấu như vậy. Cả hai loại đều có phép nhân phức, chủ đề của T4, Chương 10. Với $p \equiv 2 \pmod 3$ và $p \equiv 3 \pmod 4$, cùng hai phương trình đó cho các đường cong siêu kỳ dị (@exr:ecff-families), và @sec:eccp-mov cho thấy các đường cong này yếu. Đường cong secp256k1 là đường cong thường, và một chương trình tìm được rằng bậc nhúng của nó lớn hơn $2^{10}$. NIST cho phép dùng secp256k1 cho các ứng dụng chuỗi khối và liệt kê đường cong này ở mức an toàn 128 bit [@sp800186, Phụ lục H.2].

::: check chk:eccp-endomorphisms
1. Tìm các chữ số của $1000$ theo @eq:eccp-wnaf với $w = 4$, và đếm số phép cộng mà vòng lặp chính làm.
2. Vì sao ánh xạ $(x, y) \mapsto (\beta x, y)$ cần $p \equiv 1 \pmod 3$?
3. Trong @ex:eccp-glv-toy, hãy phân tích $k = 500$ với cùng cơ sở đó.
:::
