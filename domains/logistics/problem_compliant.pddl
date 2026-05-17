(define (problem logistics-problem)
  (:domain logistics)

  (:objects
    truck1
    package1
    loc1 loc2
  )

  (:init
    (at truck1 loc1)
    (at package1 loc1)
  )

  (:goal
    (and
      (at package1 loc2)
    )
  )


(:metric minimize (total-cost))

)