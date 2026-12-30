---
title: "Tóm tắt"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/summary.md
source_hash: "ac769fda"
translator: agent
reviewed_by: ""
---

- Một đại số Boole là một dàn phân phối có phần bù. Từ chương này trở đi, đại số một phần tử cũng được tính là một đại số Boole, và không gian Stone của nó là rỗng.
- Trong một đại số Boole, các lọc nguyên tố và các siêu lọc là như nhau. Chúng là các lọc thực sự chỉ chứa đúng một trong hai phần tử $a$ và $a'$, với mỗi $a$ (@prop:stn-prime-ultrafilter).
- Một không gian là không chiều khi các tập vừa mở vừa đóng của nó lập thành một cơ sở. Một không gian Hausdorff compact là không chiều khi và chỉ khi nó hoàn toàn không liên thông (@prop:stn-boolean-space). Các không gian này là các không gian Boole. Các ví dụ là tập Cantor, các khối lập phương Cantor, compact hóa một điểm của các không gian rời rạc, và $\beta \mathbb{N}$.
- Không gian Stone $S(A)$ là tập các siêu lọc của $A$, với cơ sở gồm các tập $\widehat{a}$. Nó là một không gian Boole, và $a \mapsto \widehat{a}$ là một đẳng cấu từ $A$ lên $\operatorname{Clop} S(A)$ (@thm:stn-stone-space). Chứng minh tính compact dùng bổ đề siêu lọc.
- Mỗi không gian Boole $X$ đồng phôi với $S(\operatorname{Clop} X)$, qua ánh xạ biến $x$ thành tập các tập vừa mở vừa đóng chứa $x$ (@thm:stn-recover).
- Các đồng cấu $A \to B$ tương ứng với các ánh xạ liên tục $S(B) \to S(A)$, với phép hợp thành bị đảo ngược. Một đồng cấu là đơn ánh khi và chỉ khi ánh xạ đối ngẫu của nó là toàn ánh. Nó là toàn ánh khi và chỉ khi ánh xạ đối ngẫu của nó là đơn ánh, và khi đó ánh xạ đối ngẫu là một phép nhúng (@thm:stn-maps). Các lọc tương ứng với các tập đóng, các iđêan với các tập mở, và các tích hữu hạn với các hợp rời (@prop:stn-dictionary).
- Không gian Stone của đại số hữu hạn-đối hữu hạn của $\mathbb{N}$ là $\mathbb{N}^*$, và không gian Stone của $\mathcal{P}(\mathbb{N})$ là $\beta \mathbb{N}$.
- Đại số Boole tự do trên một tập $G$ là $\operatorname{Clop} 2^G$, với $2^{2^n}$ phần tử khi $G$ có $n$ phần tử (@prop:stn-free).
- Hai đại số Boole bất kỳ đếm được, không có nguyên tử (và có $0 \ne 1$) đều đẳng cấu với nhau, theo một lập luận qua lại. Vậy mỗi không gian khả mêtric compact khác rỗng, không chiều và không có điểm cô lập đều đồng phôi với tập Cantor (@thm:stn-cantor).
- Một đại số Boole là đầy đủ khi và chỉ khi không gian Stone của nó là cực không liên thông (@prop:stn-complete). Các tập mở chính quy của mỗi không gian lập thành một đại số Boole đầy đủ (@prop:stn-regular-open). Các không gian Hausdorff compact cực không liên thông chính là các không gian xạ ảnh (@thm:stn-gleason, chỉ phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{FC}(\mathbb{N})$ | đại số các tập con hữu hạn và đối hữu hạn của tập các số tự nhiên | @sec:stn-opening |
| $\mathbb{N}^*$ | compact hóa một điểm của tập các số tự nhiên với tôpô rời rạc | @sec:stn-opening |
| $\operatorname{Clop} X$ | đại số các tập vừa mở vừa đóng của một không gian X | @sec:stn-boolean-spaces |
| $S(A)$ | không gian Stone của một đại số Boole A | @sec:stn-stone-space |
| $\widehat{a}$ | tập các siêu lọc chứa a | @sec:stn-stone-space |
| $\varepsilon(x)$ | siêu lọc gồm các tập vừa mở vừa đóng chứa x | @sec:stn-recover |
| $h^*$ | ánh xạ đối ngẫu của một đồng cấu h | @sec:stn-maps |
| $[s]$ | trụ gồm các điểm của một khối lập phương Cantor trùng với s | @sec:stn-boolean-spaces |
| $\operatorname{RO}(X)$ | đại số các tập mở chính quy của một không gian X | @sec:stn-complete |
| $O^\perp$ | phần bù của bao đóng của một tập mở O | @sec:stn-complete |
