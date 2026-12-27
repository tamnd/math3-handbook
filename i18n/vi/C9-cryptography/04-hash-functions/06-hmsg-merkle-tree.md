---
title: "Cây Merkle"
source: content/C9-cryptography/04-hash-functions/06-hmsg-merkle-tree.md
source_hash: "019df978"
translator: agent
reviewed_by: ""
---

Một máy chủ giữ một danh sách dài các bản ghi, và một máy khách giữ một giá trị ngắn. Sau đó máy khách yêu cầu một bản ghi và muốn kiểm tra rằng máy chủ đã không thay đổi bản ghi đó. Nếu giá trị ngắn là giá trị băm của toàn bộ danh sách, phép kiểm tra cần toàn bộ danh sách. Một cây các giá trị băm làm tốt hơn nhiều: máy khách kiểm tra một bản ghi với khoảng $\log_2 n$ giá trị băm. Merkle đưa ra những cây như vậy để ký nhiều thông điệp với một giá trị công khai [@merkle1989b]. Ngày nay các nhật ký công khai của chứng chỉ dùng những cây này để bất kỳ ai cũng có thể kiểm tra các mục của một nhật ký [@rfc6962].

Cho $H^s$ là một hàm băm kháng va chạm có đầu ra $\ell$ bit, như trong @def:hmsg-collision-resistant. Ký hiệu $\mathtt{00}$ và $\mathtt{01}$ là hai byte có các giá trị này ở hệ thập lục phân.

::: definition def:hmsg-merkle-tree (Cây Merkle)
Cho $d_0, \ldots, d_{n-1}$ là các xâu, với $n = 2^D$. Các giá trị lá là $v_{0,k} = H^s(\mathtt{00} \,\|\, d_k)$ với $k < n$. Với $j = 1, \ldots, D$ và $k < 2^{D-j}$, các giá trị nút là
$$ v_{j,k} = H^s(\mathtt{01} \,\|\, v_{j-1,2k} \,\|\, v_{j-1,2k+1}) . $$ {#eq:hmsg-node}
Các giá trị này tạo thành một **cây Merkle** với gốc $v_{D,0}$. Bằng chứng cho lá $i$ là danh sách các giá trị của nút anh em $\pi_j = v_{j,\, \lfloor i/2^j \rfloor \oplus 1}$ với $j = 0, \ldots, D - 1$, trong đó $\oplus 1$ đổi bit cuối cùng của một số.
:::

Nút $v_{j, \lfloor i/2^j \rfloor}$ là nút ở mức $j$ nằm phía trên lá $i$, và $\pi_j$ là nút anh em của nút đó, tức là nút con còn lại của cùng một nút cha. Bit $j$ của $i$ cho biết nút trên đường đi là nút con bên trái (bit 0) hay nút con bên phải (bit 1). Vậy bằng chứng và chỉ số cho bên kiểm tra mọi thứ cần thiết để tính đường đi từ lá lên gốc.

::: algorithm alg:hmsg-merkle-tree (Kiểm tra một bằng chứng của một cây Merkle)
1. đầu vào: một gốc $r$, một chỉ số $i < 2^D$, một xâu $d$ và một bằng chứng $\pi_0, \ldots, \pi_{D-1}$; đặt $v = H^s(\mathtt{00} \| d)$
2. với $j = 0, \ldots, D - 1$: nếu bit $j$ của $i$ bằng 0, thay $v$ bằng $H^s(\mathtt{01} \| v \| \pi_j)$, nếu không thì thay bằng $H^s(\mathtt{01} \| \pi_j \| v)$
3. chấp nhận nếu $v = r$, nếu không thì từ chối
:::

Với một bằng chứng đúng, phép quy nạp theo $j$ cho thấy rằng sau vòng $j$ của bước 2, giá trị $v$ là $v_{j+1, \lfloor i/2^{j+1} \rfloor}$, theo @eq:hmsg-node. Sau vòng cuối cùng, giá trị này là gốc, nên phép kiểm tra chấp nhận. Phép kiểm tra tốn $D + 1$ lần gọi $H^s$, và bằng chứng có $D$ giá trị. Với $n = 2^{20}$ bản ghi và SHA-256, bằng chứng có $20 \cdot 32 = 640$ byte, trong khi bản thân danh sách có thể chiếm hàng gigabyte. Việc xây dựng cây tốn $2n - 1$ lần gọi, và một thay đổi ở một bản ghi chỉ làm thay đổi $D + 1$ giá trị trên đường đi của bản ghi đó.

```go file=examples/C9/hashing/merkle.go region=merkle-verify
// MerkleVerify checks that d is the leaf i of a tree with the given root and
// with 2^len(proof) leaves. At level j, bit j of i says whether the value so
// far is the right child (bit 1) or the left child (bit 0).
func MerkleVerify(root [32]byte, i int, d []byte, proof [][32]byte) bool {
    if i < 0 || i>>len(proof) != 0 {
        return false
    }
    v := LeafHash(d)
    for j, p := range proof {
        if (i>>j)&1 == 1 {
            v = NodeHash(p, v)
        } else {
            v = NodeHash(v, p)
        }
    }
    return v == root
}
```

Gói này cũng xây dựng cây và các bằng chứng của cây. Các phép thử của gói kiểm tra 1000 cây ngẫu nhiên có đến 64 lá: mọi bằng chứng đúng đều qua được phép kiểm tra, một bằng chứng thất bại ở một chỉ số sai, và một thay đổi ở một byte trong một lá làm thay đổi gốc.

::: example ex:hmsg-merkle-tree (Một cây có tám lá)
Lấy SHA-256 và tám văn bản một chữ cái $\mathtt{a}, \ldots, \mathtt{h}$ làm dữ liệu, nên $D = 3$. @fig:hmsg-tree cho thấy bốn chữ số thập lục phân đầu tiên của mỗi giá trị. Gốc bắt đầu bằng `a5dac6b1ff1dca13`. Lá $\mathtt{f}$ có chỉ số $5$, viết ở hệ nhị phân là $101$. Bằng chứng của lá này là
$$ \pi_0 = \mathtt{2824a7cc}\ldots, \qquad \pi_1 = \mathtt{49dac0ee}\ldots, \qquad \pi_2 = \mathtt{33376a3b}\ldots , $$
lần lượt là giá trị của lá $\mathtt{e}$, của nút nằm phía trên $\mathtt{g}$ và $\mathtt{h}$, và của nút nằm phía trên $\mathtt{a}, \ldots, \mathtt{d}$. Phép kiểm tra bắt đầu với $v = H(\mathtt{00} \| \mathtt{f})$, là giá trị bắt đầu bằng `f5a06d3c`. Bit 0 của chỉ số bằng 1, nên $v$ trở thành $H(\mathtt{01} \| \pi_0 \| v)$, là giá trị bắt đầu bằng `91856618`. Bit 1 bằng 0, nên $v$ trở thành $H(\mathtt{01} \| v \| \pi_1)$, là giá trị bắt đầu bằng `942c3c76`. Bit 2 bằng 1, nên $v$ trở thành $H(\mathtt{01} \| \pi_2 \| v)$, và đây là gốc. Với văn bản $\mathtt{F}$ thay cho $\mathtt{f}$, cùng bằng chứng đó kết thúc tại một giá trị bắt đầu bằng `0b63bd8c`, và phép kiểm tra từ chối.
:::

::: figure fig:hmsg-tree {fig=c9-hmsg-tree width=0.9}
Cây Merkle của @ex:hmsg-merkle-tree trên tám văn bản $\mathtt{a}, \ldots, \mathtt{h}$, với bốn chữ số thập lục phân đầu tiên của mỗi giá trị. Đường đi từ lá $\mathtt{f}$ lên gốc được tô màu. Ba nút được tô nền là bằng chứng cho $\mathtt{f}$: với ba nút này và $\mathtt{f}$, bên kiểm tra tính các nút được tô màu và so sánh nút cuối cùng với gốc.
:::

Một bằng chứng sai là vô dụng, trừ khi kẻ tấn công tìm ra một va chạm. Định lý sau phát biểu điều này cho một gốc do chính kẻ tấn công chọn, là trường hợp của một máy chủ không trung thực.

::: theorem thm:hmsg-merkle-tree (Cây Merkle có tính ràng buộc)
Cho $H$ kháng va chạm, và cho $D$ cố định. Một kẻ tấn công hiệu quả nhận $s$ và cho ra một gốc $r$, một chỉ số $i < 2^D$ và hai cặp $(d, \pi)$ và $(d', \pi')$ với $d \ne d'$. Xác suất để @alg:hmsg-merkle-tree chấp nhận cả hai cặp với $r$ và $i$ là không đáng kể. Từ hai cặp như vậy, ta tìm được một va chạm của $H^s$ với thêm $2D + 2$ lần gọi $H^s$.
:::

::: proof
Hãy chạy phép kiểm tra trên cả hai cặp. Gọi $u_0 = \mathtt{00} \| d$ và $u'_0 = \mathtt{00} \| d'$ là các đầu vào của bước 1, và gọi $u_{j+1}$ và $u'_{j+1}$ là các đầu vào của $H^s$ trong vòng $j$ của bước 2. Gọi $w_j = H^s(u_j)$ và $w'_j = H^s(u'_j)$ là các giá trị nhận được sau các lần gọi đó. Cả hai phép kiểm tra đều chấp nhận, nên $w_D = r = w'_D$.

Các đầu vào $u_0$ và $u'_0$ khác nhau, vì $d \ne d'$. Gọi $j$ là chỉ số lớn nhất trong $0, \ldots, D$ có $u_j \ne u'_j$. Nếu $j = D$ thì $H^s(u_D) = r = H^s(u'_D)$ là một va chạm. Nếu $j < D$ thì $u_{j+1} = u'_{j+1}$. Cả hai đầu vào này đều là $\mathtt{01}$ theo sau là hai giá trị $\ell$ bit, trong đó giá trị đã tính đến lúc đó nằm ở phía do bit $j$ của $i$ quy định, cùng một phía cho cả hai phép kiểm tra. Vậy $w_j = w'_j$, và $H^s(u_j) = H^s(u'_j)$ là một va chạm. Trong cả hai trường hợp, một kẻ tấn công chạy thêm các phép kiểm tra này sẽ tìm ra một va chạm của $H^s$ mỗi khi cả hai cặp được chấp nhận, nên điều này xảy ra với xác suất không đáng kể.
:::

Chứng minh không dùng hai byte $\mathtt{00}$ và $\mathtt{01}$, vì $D$ cố định và cả hai phép kiểm tra có cùng số vòng. Hai byte này có vai trò khi bên kiểm tra không cố định độ sâu.

::: pitfall pit:hmsg-leaf-node (Lá và nút phải khác nhau)
Nếu không có các byte $\mathtt{00}$ và $\mathtt{01}$, một giá trị lá là $H(d)$ và một giá trị nút là $H(L \| R)$. Khi đó xâu $d = L \| R$ gồm hai giá trị con của một nút bên trong được chấp nhận như một lá nằm cao hơn một mức, với bằng chứng ngắn hơn mà nút đó có, mặc dù xâu này chưa bao giờ là một bản ghi. RFC 6962 thêm hai byte này vì lý do đó [@rfc6962, Mục 2.1]. @exr:hmsg-tree-domains chỉ ra rằng khi có các byte này, một bằng chứng có độ dài sai cũng cho một va chạm.
:::

::: check chk:hmsg-merkle-tree
1. Trong một cây có $2^{30}$ lá, một bằng chứng có bao nhiêu giá trị, và có bao nhiêu byte với SHA-256?
2. Trong @ex:hmsg-merkle-tree, những giá trị nào tạo thành bằng chứng cho lá $\mathtt{c}$?
3. Một máy chủ thay đổi một bản ghi và công bố gốc mới. Những giá trị nào của cây thay đổi?
:::
