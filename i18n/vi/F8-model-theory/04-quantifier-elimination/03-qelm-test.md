---
title: "Một tiêu chuẩn"
source: content/F8-model-theory/04-quantifier-elimination/03-qelm-test.md
source_hash: "d6dcc82b"
translator: agent
reviewed_by: ""
---

Tìm một thuật toán cho mỗi lý thuyết mới là việc khó, vì ta phải theo dõi các công thức. Tiêu chuẩn của mục này làm việc với các phần tử và các mô hình. Tiêu chuẩn hỏi xem hai mô hình có chung một số phần tử có đồng ý với nhau về các phần tử ấy hay không.

## Hai mô hình có một phần chung

Một *cấu trúc con chung* của hai $\mathcal{L}$-cấu trúc $\mathfrak{M}$ và $\mathfrak{N}$ là một cấu trúc $\mathfrak{A}$ vừa là cấu trúc con của $\mathfrak{M}$, vừa là cấu trúc con của $\mathfrak{N}$. Vậy mỗi ký hiệu hàm có cùng các giá trị trên $A$ trong $\mathfrak{M}$ và trong $\mathfrak{N}$, mỗi vị từ có cùng chân trị trên $A$, và mỗi hằng có cùng giá trị. Một miền thì không rỗng. Nhưng nếu $\mathcal{L}$ không có ký hiệu hằng, ta đặt một ngoại lệ: khi đó ta cũng coi tập *rỗng* là một cấu trúc con chung của hai cấu trúc bất kỳ. Bộ duy nhất trong tập này là bộ rỗng.

::: theorem thm:qelm-separation (Khi nào một công thức tương đương với một công thức không có lượng từ)
Cho $T$ là một $\mathcal{L}$-lý thuyết và $\varphi(x)$ là một $\mathcal{L}$-công thức, trong đó $x$ là một bộ $n \geq 0$ biến. Các điều kiện sau tương đương.

1. Có một công thức $\theta(x)$ không có lượng từ thỏa mãn $T \models \forall x \, (\varphi(x) \leftrightarrow \theta(x))$.
2. Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các mô hình của $T$ có một cấu trúc con chung $\mathfrak{A}$, và cho $a$ là một bộ có độ dài $n$ trong $A$. Nếu $\mathfrak{M} \models \varphi(a)$, thì $\mathfrak{N} \models \varphi(a)$.
:::

::: proof
*Từ 1 suy ra 2.* Chân trị của $\theta(a)$ là như nhau trong $\mathfrak{M}$, trong $\mathfrak{A}$ và trong $\mathfrak{N}$ (@prop:fol-substructure-qf). Nếu $A$ rỗng, thì $n = 0$, và $\theta$ được dựng từ $\bot$. Vậy chân trị của $\theta$ là như nhau trong mọi cấu trúc.

*Từ 2 suy ra 1.* Lấy một bộ $c$ gồm $n$ hằng mới. Gọi $\Gamma$ là tập mọi câu $\theta(c)$, trong đó $\theta(x)$ là một $\mathcal{L}$-công thức không có lượng từ sao cho $T \models \forall x \, (\varphi(x) \to \theta(x))$. Ta khẳng định rằng
$$ T \cup \Gamma \models \varphi(c) . $$
Nếu khẳng định này đúng, thì theo tính compact (@cor:lsk-compactness-consequence), chỉ cần hữu hạn phần tử $\theta_1(c), \dots, \theta_r(c)$ của $\Gamma$. Gọi $\theta$ là hội của các công thức này, hoặc là $\neg \bot$ khi $r = 0$. Khi đó $T \models \theta(c) \to \varphi(c)$, và $T \models \varphi(c) \to \theta(c)$ theo cách chọn $\Gamma$. Theo @lem:mstr-new-constants, ta có thể thay $c$ bằng các biến, và đó là điều kiện 1.

Giả sử khẳng định này sai. Khi đó có một mô hình $\mathfrak{N}$ của $T$ và một bộ $a$ trong $N$ sao cho $\mathfrak{N} \models \neg \varphi(a)$ và $\mathfrak{N} \models \theta(a)$ với mỗi $\theta(c) \in \Gamma$. Ta tìm một mô hình $\mathfrak{M}$ của $T$ trong đó có một bộ $b$ thỏa mãn $\varphi$ và thỏa mãn đúng những công thức không có lượng từ mà $a$ thỏa mãn trong $\mathfrak{N}$.

*Bước 1, các ký hiệu mới.* Ta lại dùng các hằng $c$.

*Bước 2, các câu.* Cho $\Sigma$ gồm $T$, câu $\varphi(c)$, và mọi $\theta(c)$ với một công thức $\theta(x)$ không có lượng từ sao cho $\mathfrak{N} \models \theta(a)$.

*Bước 3, một phần hữu hạn.* Các câu thuộc loại cuối cùng trong một phần hữu hạn có hội là một câu $\theta(c)$ thỏa mãn $\mathfrak{N} \models \theta(a)$, và $\theta$ không có lượng từ.

*Bước 4, một mô hình của phần hữu hạn.* Nếu $T \cup \{\varphi(c), \theta(c)\}$ không có mô hình, thì $T \models \forall x \, (\varphi(x) \to \neg \theta(x))$ theo @lem:mstr-new-constants. Khi đó $\neg \theta(c) \in \Gamma$ và $\mathfrak{N} \models \neg \theta(a)$, mâu thuẫn.

Theo tính compact, có một mô hình $\mathfrak{M}$ của $T$ và một bộ $b$ trong $M$ thỏa mãn $\mathfrak{M} \models \varphi(b)$, sao cho $\mathfrak{M} \models \theta(b)$ mỗi khi $\theta$ không có lượng từ và $\mathfrak{N} \models \theta(a)$. Dùng $\neg \theta$ thay cho $\theta$, ta được “khi và chỉ khi”. Xét ánh xạ đưa giá trị $t(a)$ của một hạng thức trong $\mathfrak{N}$ tới giá trị $t(b)$ trong $\mathfrak{M}$. Ánh xạ này được xác định tốt và là đơn ánh, vì $t(a) = t'(a)$ khi và chỉ khi $t(b) = t'(b)$. Ánh xạ này bảo toàn các hàm và các hằng, và bảo toàn các vị từ cũng nhờ sự tương đương ấy. Vậy ánh xạ này là một đẳng cấu từ cấu trúc con $\mathfrak{A}$ của $\mathfrak{N}$ sinh bởi $a$ tới một cấu trúc con của $\mathfrak{M}$, và đưa $a$ tới $b$. Nếu không có hạng thức nào, vì $n = 0$ và không có hằng, thì $\mathfrak{A}$ rỗng. Ta đổi tên các phần tử của $\mathfrak{M}$ sao cho đẳng cấu này trở thành ánh xạ đồng nhất. Khi đó $\mathfrak{A}$ là một cấu trúc con chung và $\mathfrak{M} \models \varphi(a)$. Theo điều kiện 2, $\mathfrak{N} \models \varphi(a)$, mâu thuẫn.
:::

::: example ex:qelm-empty (Vì sao cần tập rỗng)
Cho ngôn ngữ có một vị từ một ngôi $P$. Cho $T$ nói rằng có vô hạn phần tử, và rằng tất cả các phần tử thuộc $P$ hoặc không phần tử nào thuộc $P$. Hai mô hình có một phần tử chung $a$ thì đồng ý với nhau: nếu $P(a)$ đúng, thì mọi phần tử của cả hai mô hình đều thuộc $P$. Vị từ này không cho thêm điều gì khác, và lý thuyết các tập vô hạn có tính chất khử lượng từ. Vậy hai mô hình đồng ý với nhau về mọi công thức nói về các phần tử chung. Nhưng câu $\forall x \, P(x)$ đúng trong một số mô hình của $T$ và sai trong những mô hình khác, nên không câu không có lượng từ nào tương đương với câu này. Tiêu chuẩn phát hiện điều đó nhờ cấu trúc con chung rỗng. Nếu $\mathcal{L}$ có một hằng, thì mỗi cấu trúc con chung chứa giá trị của hằng ấy, và không cần ngoại lệ nào.
:::

## Tiêu chuẩn

Theo @lem:dfn-qe-one, ta chỉ phải xét các công thức có một lượng từ. Từ đó ta được dạng của tiêu chuẩn mà ta dùng từ đây về sau.

::: theorem thm:qelm-test (Tiêu chuẩn khử lượng từ)
Với một $\mathcal{L}$-lý thuyết $T$, các điều kiện sau tương đương.

1. Lý thuyết $T$ có tính chất khử lượng từ.
2. Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các mô hình của $T$ có một cấu trúc con chung $\mathfrak{A}$. Cho $\varphi(x, a)$ là một hội các literal theo một biến $x$ với một bộ tham số $a$ trong $A$. Nếu $\varphi(x, a)$ có một nghiệm trong $\mathfrak{M}$, thì $\varphi(x, a)$ có một nghiệm trong $\mathfrak{N}$.
3. Như điều kiện 2, nhưng chỉ đòi hỏi có nghiệm trong một mở rộng sơ cấp nào đó của $\mathfrak{N}$.
:::

::: proof
*Từ 1 suy ra 2.* Đây là phần 1 của @prop:qelm-elementary cho công thức $\exists x \, \varphi(x, y)$. Nếu $A$ rỗng, thì $a$ rỗng, và câu $\exists x \, \varphi(x)$ tương đương với $\bot$ hoặc với $\neg \bot$ modulo $T$.

*Từ 2 suy ra 3.* Cấu trúc $\mathfrak{N}$ là một mở rộng sơ cấp của chính nó.

*Từ 3 suy ra 1.* Cho $\varphi(x, y)$ là một hội các literal. Nếu $\exists x \, \varphi(x, a)$ đúng trong $\mathfrak{M}$, thì theo điều kiện 3, công thức này đúng trong một mở rộng sơ cấp của $\mathfrak{N}$, nên đúng trong $\mathfrak{N}$. Đây là điều kiện 2 của @thm:qelm-separation cho công thức $\exists x \, \varphi(x, y)$. Vậy công thức này tương đương với một công thức không có lượng từ có cùng các biến tự do. Theo @lem:dfn-qe-one, $T$ có tính chất khử lượng từ.
:::

@fig:qelm-test cho thấy việc ta phải làm. Một nghiệm $d$ trong $\mathfrak{M}$ đã cho, và ta tìm một nghiệm $e$ ở phía bên kia.

::: figure fig:qelm-test {fig=f8-qelm-test width=0.95}
Tiêu chuẩn. Các mô hình $\mathfrak{M}$ và $\mathfrak{N}$ có chung cấu trúc con $\mathfrak{A}$ chứa các tham số $a$. Phần tử $d$ là nghiệm của $\varphi(x, a)$ trong $\mathfrak{M}$. Ta cần một phần tử $e$ thỏa mãn $\varphi(e, a)$ trong $\mathfrak{N}$ hoặc trong một mở rộng sơ cấp $\mathfrak{N}^*$. Hình vẽ không cho thấy rằng các tập có thể vô hạn và rằng $\mathfrak{M}$ và $\mathfrak{N}$ có thể có nhiều phần tử chung hơn.
:::

::: example ex:qelm-test-dlo (Các thứ tự trù mật theo tiêu chuẩn)
Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các thứ tự trù mật không có điểm đầu mút, và cho $A$ là một tập con chung, có thể rỗng, với cùng một thứ tự trong cả hai. Cho $d \in M$ là một nghiệm của $\varphi(x, a)$. Nếu $d$ là một thành phần của $a$, thì $d \in N$ cũng là một nghiệm trong $\mathfrak{N}$. Nếu không, gọi $u$ là thành phần lớn nhất của $a$ nằm dưới $d$ và $v$ là thành phần nhỏ nhất nằm trên $d$, nếu chúng tồn tại. Thứ tự $\mathfrak{N}$ có một điểm $e$ nằm giữa $u$ và $v$, hoặc trên $u$, hoặc dưới $v$, hoặc một điểm bất kỳ, tùy từng trường hợp. Khi đó vị trí của $e$ so với các thành phần của $a$ giống như vị trí của $d$, nên mọi literal của $\varphi$ có cùng chân trị tại $e$ và tại $d$. Vậy $\operatorname{DLO}$ có tính chất khử lượng từ. Trong chứng minh này, ta không phải viết lại công thức nào.
:::

Hai nhận xét sau giúp ích trong các ví dụ. Thứ nhất, tiêu chuẩn xét một biến và một lượng từ tồn tại. Ta không bao giờ xét các công thức có nhiều lượng từ hơn. Thứ hai, ta có thể làm cho $\mathfrak{A}$ lớn hơn. Nếu $\mathfrak{B}$ là một mở rộng của $\mathfrak{A}$ và cả $\mathfrak{M}$ và $\mathfrak{N}$ đều chứa các bản sao của $\mathfrak{B}$ trên $\mathfrak{A}$, thì sau khi đổi tên các phần tử, $\mathfrak{B}$ là một cấu trúc con chung. Với các trường, trước hết ta lấy trường các thương của $\mathfrak{A}$, rồi lấy một bao đóng đại số. Chương 5 làm như vậy.

::: check chk:qelm-test

1. Đặt $\mathfrak{M} = (\mathbb{Z}, <)$. Lập một bản sao $\mathfrak{N}$ của $\mathfrak{M}$ trong đó điểm $0$ giữ tên của mình và điểm $1$ nhận tên $2$. Khi đó $\{0, 2\}$ là một cấu trúc con chung. Công thức $\varphi(x, a)$ nào cho thấy lý thuyết của $(\mathbb{Z}, <)$ không thỏa mãn tiêu chuẩn?
2. Trong chứng minh của @thm:qelm-separation, ta dùng việc $\mathfrak{M}$ là một mô hình của $T$ ở chỗ nào?
3. Trong tiêu chuẩn, vì sao $\varphi$ không cần chứa phép tuyển?
:::
