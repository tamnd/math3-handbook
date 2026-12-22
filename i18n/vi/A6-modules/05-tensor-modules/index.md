---
title: Tích tensor của các môđun
source: content/A6-modules/05-tensor-modules/index.md
source_hash: "1e628ab1"
translator: agent
reviewed_by: ""
---

A2 đã xây dựng tích tensor của hai không gian vectơ, không gian mà trong đó các ánh xạ song tuyến tính trở thành tuyến tính. Chương này xây dựng nó cho các môđun trên một vành, và khi đó kết quả có thể nhỏ hơn nhiều so với những gì A2 gợi ý: $\mathbb{Z}/4 \otimes \mathbb{Z}/6$ có hai phần tử, và $\mathbb{Q} \otimes \mathbb{Z}/n$ có một phần tử. Trước hết chương tìm các ánh xạ cần được phân tích qua tích tensor, đó là các ánh xạ cân bằng. Sau đó chương dựng $M \otimes_R N$ như một thương của một nhóm abel tự do và chứng minh tính chất phổ dụng của nó. Chương tính các tích tensor trên $\mathbb{Z}$, chỉ ra rằng phép lấy tích tensor chỉ giữ tính khớp ở đầu bên phải, đổi vành bằng mở rộng vô hướng, và nhân các đại số với nhau. Các mục cuối viết tích tensor của hai trường thành một tích các vành, từ các nhân tử của một đa thức. Gói Go tính các tích tensor này, và các phép thử của nó kiểm tra các con số chính của chương. @fig:tnsm-opening cho thấy tính chất phổ dụng, trong trường hợp tổng quát và cho $\mathbb{Z}/4 \otimes \mathbb{Z}/6$.

::: figure fig:tnsm-opening {fig=a6-tnsm-opening width=0.95}
Tính chất phổ dụng của tích tensor. (a) Một ánh xạ cân bằng $\beta$ từ $M \times N$ đến một nhóm abel $A$ phân tích qua ánh xạ $\otimes$ bằng đúng một đồng cấu $\tilde\beta$, là mũi tên nét đứt. (b) Trường hợp $\mathbb{Z}/4 \times \mathbb{Z}/6$ trên $\mathbb{Z}$: ánh xạ $(a, b) \mapsto ab \bmod 2$ là ánh xạ tổng quát nhất, và $\tilde\beta$ là một đẳng cấu từ $\mathbb{Z}/4 \otimes \mathbb{Z}/6$ lên $\mathbb{Z}/2$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- xác định xem một ánh xạ có cân bằng hay không, và dùng các ánh xạ cân bằng để chỉ ra rằng một tensor khác $0$;
- dựng $M \otimes_R N$ từ các phần tử sinh và quan hệ, và phát biểu và sử dụng tính chất phổ dụng của nó;
- tính $\mathbb{Z}/m \otimes \mathbb{Z}/n$, $\mathbb{Q} \otimes A$, $R/I \otimes_R M$ và tích tensor của hai nhóm abel hữu hạn sinh;
- lấy tích tensor của một dãy khớp, và chỉ ra chỗ tính khớp có thể không còn đúng;
- đổi vành của một môđun hoặc một ma trận bằng mở rộng vô hướng;
- nhân trong tích tensor của hai đại số, và tìm $M_m(k) \otimes M_n(k)$ và $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$;
- viết tích tensor của hai trường có dạng $k[x]/(f)$ thành một tích các vành, bằng tay và bằng chương trình của chương.

## Kiến thức cần có

Từ A2, Chương 11, bạn cần [[tensor-product|tích tensor]] của các không gian vectơ và tính chất phổ dụng của nó (@def:tp-tensor-product, @thm:tp-universal, @thm:tp-basis), [[kronecker-product|tích Kronecker]] và các quy tắc của nó (@def:tp-kronecker, @prop:tp-kronecker-rules, @prop:tp-kronecker-eigen) và phép phức hóa (@def:tp-complexification). Từ A2, Chương 7, bạn cần [[companion-matrix|ma trận đồng hành]] (@def:rcf-companion, @thm:rcf-cyclic-companion). Từ A4, bạn cần [[quotient-ring|vành thương]] và các nghiệm ghép thêm (@prop:rquo-irreducible-maximal), định lý phần dư Trung Hoa cho vành (@thm:rcrt-crt, @prop:rcrt-idempotent-split) và bổ đề Gauss (@thm:pring-gauss-lemma). Bạn cũng cần [[free-module|môđun tự do]], tổng trực tiếp và trình bày (@def:modh-free, @thm:modh-free-universal, @def:modh-direct-sum, @def:modh-presentation), cùng [[smith-normal-form|dạng chuẩn Smith]] với cấu trúc của các nhóm abel hữu hạn (@cor:snf-abelian-groups, @thm:snf-elementary). Từ Chương 1, bạn cần [[right-module|môđun phải]] và [[bimodule|song môđun]] (@def:lmod-right-module, @def:lmod-bimodule), và từ Chương 2, bạn cần dãy khớp của các môđun (@ex:exsq-two).
