---
title: Tóm tắt
source: content/A6-modules/09-length-krull-schmidt/summary.md
source_hash: "fa0df997"
translator: agent
reviewed_by: ""
---

- Một môđun là môđun Artin khi mỗi dây chuyền giảm các môđun con đều dừng (@def:flen-artinian-module). $\mathbb{Z}$ là môđun Noether nhưng không Artin, còn $\mathbb{Z}(p^\infty)$ là môđun Artin nhưng không Noether (@prop:flen-prufer). Cả hai điều kiện đều truyền sang môđun con, thương và mở rộng (@prop:flen-extension).
- Một vành có thể chỉ Noether ở một phía (@prop:flen-left-not-right). Các đại số hữu hạn chiều trên một trường, và $M_n(D)$ trên một vành chia, là Noether và Artin ở cả hai phía.
- Hai dãy hợp thành bất kỳ của một môđun đều tương đương (@thm:flen-jordan-holder). Một môđun có độ dài hữu hạn khi và chỉ khi nó là môđun Noether và Artin (@thm:flen-finite-length).
- Độ dài cộng tính trên các dãy khớp ngắn (@thm:flen-length-additive). Trên một miền iđêan chính, $\ell(R/(a))$ với $a \neq 0$ là số nhân tử nguyên tố của $a$, tính cả bội (@prop:flen-zn-length), và $\ell(D^n) = n$ trên một vành chia (@prop:flen-vector-space). @alg:flen-length tính độ dài của một nhóm abel hữu hạn.
- Với một tự đồng cấu $f$ của một môđun có độ dài hữu hạn, $M = \ker f^n \oplus f^n(M)$ với $n$ đủ lớn (@thm:flen-fitting), và @alg:flen-fitting tìm phân tích này cho một ma trận bằng hạng. Trên một môđun không phân tích được có độ dài hữu hạn, mỗi tự đồng cấu hoặc lũy linh hoặc khả nghịch (@cor:flen-nilpotent-or-unit).
- Một vành là vành địa phương khi các phần tử không khả nghịch của nó đóng với phép cộng (@def:flen-local-ring), và khi đó chúng tạo thành iđêan trái tối đại duy nhất (@prop:flen-local-ideal). Một môđun có độ dài hữu hạn không phân tích được khi và chỉ khi vành tự đồng cấu của nó là vành địa phương (@thm:flen-local-endomorphisms).
- Một môđun có độ dài hữu hạn là tổng trực tiếp của các môđun không phân tích được, duy nhất sai khác thứ tự và đẳng cấu (@thm:flen-krull-schmidt). Trên $k[x]$, các hạng tử là các $k[x]/(p^e)$ (@prop:flen-kx-indecomposable), và điều này cho tính duy nhất của dạng Jordan. Khi không có độ dài hữu hạn, phân tích không nhất thiết duy nhất: $I \oplus J \cong R \oplus R$ trên $\mathbb{Z}[\sqrt{-5}]$ (@prop:flen-ks-fails).
