(define (domain ferry)
  (:requirements :strips :action-costs)

  (:predicates
    (observed_obs1)
    (observed_obs2)
    (at ?car ?loc)
    (ferry-at ?loc)
    (in-ferry ?car)
  )

  

(:functions
    (total-cost)
)

(:action board
    :parameters (?car ?loc)
    :precondition (and
      (at ?car ?loc)
      (ferry-at ?loc)
    )
    :effect (and
      (in-ferry ?car)
      (not (at ?car ?loc))
        (increase (total-cost) 1)
    )
  )

  (:action sail
    :parameters (?from ?to)
    :precondition (ferry-at ?from)
    :effect (and
      (ferry-at ?to)
      (not (ferry-at ?from))
        (increase (total-cost) 1)
    )
  )

  (:action debark
    :parameters (?car ?loc)
    :precondition (and
      (in-ferry ?car)
      (ferry-at ?loc)
    )
    :effect (and
      (at ?car ?loc)
      (not (in-ferry ?car))
        (increase (total-cost) 1)
    )
  )
)