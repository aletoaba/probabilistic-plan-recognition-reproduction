(define (domain satellite)

  (:requirements :strips)

  (:predicates

    (satellite ?s)
    (instrument ?i)
    (direction ?d)

    (on-board ?i ?s)
    (supports ?i ?d)

    (pointing ?s ?d)

    (power-avail ?s)
    (power-on ?i)

    (calibrated ?i)

    (have-image ?d)
  )

  ;; =====================================================
  ;; TURN SATELLITE
  ;; =====================================================

  (:action turn-to

    :parameters (?sat ?from ?to)

    :precondition
      (pointing ?sat ?from)

    :effect
      (and
        (pointing ?sat ?to)
        (not (pointing ?sat ?from))
      )
  )

  ;; =====================================================
  ;; SWITCH ON INSTRUMENT
  ;; =====================================================

  (:action switch-on

    :parameters (?inst ?sat)

    :precondition
      (and
        (on-board ?inst ?sat)
        (power-avail ?sat)
      )

    :effect
      (and
        (power-on ?inst)
        (not (power-avail ?sat))
      )
  )

  ;; =====================================================
  ;; CALIBRATE
  ;; =====================================================

  (:action calibrate

    :parameters (?sat ?inst ?dir)

    :precondition
      (and
        (on-board ?inst ?sat)
        (supports ?inst ?dir)
        (power-on ?inst)
        (pointing ?sat ?dir)
      )

    :effect
      (and
        (calibrated ?inst)
      )
  )

  ;; =====================================================
  ;; TAKE IMAGE
  ;; =====================================================

  (:action take-image

    :parameters (?sat ?dir ?inst)

    :precondition
      (and
        (calibrated ?inst)
        (power-on ?inst)
        (pointing ?sat ?dir)
      )

    :effect
      (and
        (have-image ?dir)
      )
  )
)