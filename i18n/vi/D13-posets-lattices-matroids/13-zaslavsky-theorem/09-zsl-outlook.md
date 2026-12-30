---
title: "Ngoài các số thực"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/09-zsl-outlook.md
source_hash: "ef57d6eb"
translator: agent
reviewed_by: ""
---

Các miền cần đến thứ tự của các số thực: một điểm nằm ở một phía của một siêu phẳng hoặc ở phía kia. Trên các số phức, một siêu phẳng không cắt không gian thành các phần, nhưng đa thức đặc trưng vẫn đếm một thứ gì đó. Mục này phát biểu kết quả đó, rồi nói bằng lời những gì khác mà một sắp xếp thực cho ta.

## Phần bù của một sắp xếp phức

Cho $\mathcal{A}$ là một tập hữu hạn các siêu phẳng của $\mathbb{C}^{\ell}$ mà mọi siêu phẳng đều chứa $0$, và gọi $M_{\mathcal{A}} = \mathbb{C}^{\ell} \setminus \bigcup \mathcal{A}$ là phần bù của nó. Tôpô gán cho $M_{\mathcal{A}}$ các *số Betti* $b_0(M_{\mathcal{A}}), b_1(M_{\mathcal{A}}), \dots$ của nó, tức là số chiều của các nhóm đối đồng điều của nó với hệ số phức, và *đa thức Poincaré* $\pi(\mathcal{A}, t) = \sum_i b_i(M_{\mathcal{A}}) t^i$. Cuốn sách này không định nghĩa đối đồng điều, và không dùng sự kiện nào dưới đây trong một chứng minh.

::: theorem thm:zsl-orlik-solomon (Orlik và Solomon) {lean="none: stated without proof; the proof needs the cohomology of complex manifolds, which Mathlib does not have in this form"}
Cho $\mathcal{A}$ là một sắp xếp tâm trong $\mathbb{C}^{\ell}$ mà các siêu phẳng đều chứa $0$, với dàn các giao $L$, hạng $r(X) = \ell - \dim X$ và $\mu(X) = \mu(\hat{0}, X)$. Khi đó đa thức Poincaré của $M_{\mathcal{A}}$ là
$$ \pi(\mathcal{A}, t) = \sum_{X \in L} \mu(X) \, (-t)^{r(X)} = (-t)^{\ell} \, \chi(\mathcal{A}, -1/t) . $$ {#eq:zsl-orlik-solomon}
:::

Đây là (1.4) và Theorem 5.2 của [@orliksolomon1980]. Theorem 5.2 cho nhiều hơn: một cách biểu diễn vành đối đồng điều bằng các phần tử sinh và các hệ thức chỉ phụ thuộc vào $L$. Dạng thứ hai trong @eq:zsl-orlik-solomon suy ra từ @eq:har-characteristic với $\dim X = \ell - r(X)$. Theo @prop:har-geometric và phần 3 của @thm:mfl-sign, ta có $(-1)^{r(X)} \mu(X) > 0$. Vậy
$$ b_i(M_{\mathcal{A}}) = \sum_{r(X) = i} \lvert \mu(X) \rvert , $$
và $b_i(M_{\mathcal{A}})$ là giá trị tuyệt đối của một hệ số của $\chi(\mathcal{A}, t)$. Với $\mathcal{B}_{\ell}$ trên $\mathbb{C}$, với $\chi = t (t - 1) \cdots (t - \ell + 1)$, điều này cho công thức Arnold
$$ \pi(\mathcal{B}_{\ell}, t) = (1 + t)(1 + 2t) \cdots (1 + (\ell - 1) t) , $$
đó là (1.1) của [@orliksolomon1980].

Cho các phương trình của các siêu phẳng có hệ số thực, và gọi $\mathcal{A}_{\mathbb{R}}$ là sắp xếp thực có cùng các phương trình đó. Khi đó $L$ là cùng một dàn, và @eq:zsl-mu-sum cho $\pi(\mathcal{A}, 1) = \sum_X \lvert \mu(X) \rvert = R(\mathcal{A}_{\mathbb{R}})$. Vậy số miền thực bằng tổng các số Betti phức. Orlik và Solomon gọi điều này là một sự trùng hợp và dẫn chiếu tới Zaslavsky về phép đếm đó [@orliksolomon1980, p. 169]. Với $\mathcal{B}_{\ell}$, cả hai vế đều bằng $\ell!$. Orlik và Solomon cũng ghi chú rằng công thức của $\pi(\mathcal{A}, t)$ đúng cho các siêu phẳng afin không cùng chứa $0$, với tập sắp thứ tự các giao thay cho $L$ [@orliksolomon1980, p. 169].

## Đường cong thay cho đường thẳng

Một sắp xếp thực cho nhiều hơn các con số. Mỗi mặt có một vectơ dấu trong $\{+, 0, -\}^{\mathcal{A}}$ (@sec:zsl-faces), và tập các vectơ dấu này chứa toàn bộ dàn các mặt. Ta có thể vẽ trong mặt phẳng các đường cong thay cho các đường thẳng, sao cho mỗi cặp đường cong cắt nhau tại chính xác một điểm. Các đường cong như vậy là các *giả đường thẳng* (pseudoline), và chúng cũng có miền, mặt và vectơ dấu. Các *matroid định hướng* (oriented matroid) lấy các tập vectơ dấu thỏa mãn một vài tiên đề làm điểm xuất phát, theo cách mà Chương 8 lấy các tiên đề của các tập độc lập. Cuốn sách này không bàn về giả đường thẳng hay matroid định hướng.
